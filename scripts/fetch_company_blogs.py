#!/usr/bin/env python3
"""Fetch recent blog posts from tracked AI lab, RL-env, eval, and safety blogs.

Policy:
- Uses standard HTTP GET on official RSS/Atom feeds, XML sitemaps, and public blog index HTML.
- Detects Cloudflare/CAPTCHA/anti-bot challenges cleanly and skips them with status='blocked_antibot'
  (never bypasses anti-bot/CAPTCHA gates).
- Output posts are URL-only typed resources (never mints PPR-* IDs).
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date, datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
import html
import json
from pathlib import Path
import re
import sys
from typing import Any
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

USER_AGENT = "CrossRepoPapersBlogWatcher/1.0 (+https://github.com/jonathangorbachev/cross-repo-papers)"

ANTIBOT_MARKERS = (
    "cf-browser-verification",
    "challenge-platform",
    "just a moment...",
    "enable javascript and cookies to continue",
    "verify you are human",
    "checking your browser before accessing",
    "cf-turnstile",
    "hcaptcha.com/1/api.js",
    "datadome",
    "attention required! | cloudflare",
)

MONTH_MAP = {
    "jan": 1, "january": 1,
    "feb": 2, "february": 2,
    "mar": 3, "march": 3,
    "apr": 4, "april": 4,
    "may": 5,
    "jun": 6, "june": 6,
    "jul": 7, "july": 7,
    "aug": 8, "august": 8,
    "sep": 9, "sept": 9, "september": 9,
    "oct": 10, "october": 10,
    "nov": 11, "november": 11,
    "dec": 12, "december": 12,
}

ISO_DATE_RE = re.compile(r"(?<![0-9])(202[0-9])-(\d{2})-(\d{2})(?![0-9])")
SLASH_DATE_RE = re.compile(r"/(202[0-9])/(\d{2})/(\d{2})/")
TEXT_DATE_RE = re.compile(
    r"\b(Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|"
    r"Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
    r"\.?\s+(\d{1,2}),?\s+(202[0-9])\b",
    re.I,
)
TEXT_DATE_DMY_RE = re.compile(
    r"\b(\d{1,2})\s+(Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|"
    r"Jul(?:y)?|Aug(?:ust)?|Sep(?:t(?:ember)?)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
    r"\.?\s+(202[0-9])\b",
    re.I,
)


def is_antibot_response(status: int, text: str) -> bool:
    low = (text or "")[:12000].lower()
    if any(m in low for m in ANTIBOT_MARKERS):
        return True
    if status in (403, 429, 503) and ("cloudflare" in low or "captcha" in low or "access denied" in low):
        return True
    return False


def http_get(url: str, timeout: int = 20, retries: int = 2) -> tuple[int, str, str]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/rss+xml, application/atom+xml, application/xml, text/html, */*;q=0.8",
        },
    )
    last_st, last_body, last_url = 0, "", url
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                raw = resp.read(2_500_000)
                return resp.status, raw.decode("utf-8", errors="replace"), resp.geturl()
        except urllib.error.HTTPError as e:
            try:
                body = e.read(200_000).decode("utf-8", errors="replace")
            except Exception:
                body = ""
            last_st, last_body, last_url = e.code, body, url
            if e.code in (400, 401, 403, 404, 410, 451):
                break
        except Exception:
            last_st, last_body, last_url = 0, "", url
    return last_st, last_body, last_url


def parse_date_string(raw: str | None) -> date | None:
    if not raw:
        return None
    s = html.unescape(raw).strip()
    if not s:
        return None
    # ISO YYYY-MM-DD
    m = ISO_DATE_RE.search(s)
    if m:
        try:
            return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            pass
    # RFC 2822 (RSS pubDate)
    try:
        dt = parsedate_to_datetime(s)
        return dt.date()
    except Exception:
        pass
    # Month DD, YYYY
    m = TEXT_DATE_RE.search(s)
    if m:
        try:
            return date(int(m.group(3)), MONTH_MAP[m.group(1).lower()], int(m.group(2)))
        except (ValueError, KeyError):
            pass
    # DD Month YYYY
    m = TEXT_DATE_DMY_RE.search(s)
    if m:
        try:
            return date(int(m.group(3)), MONTH_MAP[m.group(2).lower()], int(m.group(1)))
        except (ValueError, KeyError):
            pass
    return None


def date_from_url(url: str) -> date | None:
    m = SLASH_DATE_RE.search(url)
    if m:
        try:
            return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            pass
    m = ISO_DATE_RE.search(url)
    if m:
        try:
            return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
        except ValueError:
            pass
    return None


def _strip_ns(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower()


def parse_feed_xml(xml_text: str, base_url: str) -> list[dict[str, Any]]:
    posts: list[dict[str, Any]] = []
    try:
        root = ET.fromstring(xml_text.strip().encode("utf-8", errors="ignore"))
    except ET.ParseError:
        return posts
    rtag = _strip_ns(root.tag)
    if rtag == "rss" or rtag == "rdf":
        for item in root.iter():
            if _strip_ns(item.tag) != "item":
                continue
            title = ""
            link = ""
            pub = ""
            desc = ""
            for ch in item:
                t = _strip_ns(ch.tag)
                txt = (ch.text or "").strip()
                if t == "title" and not title:
                    title = html.unescape(txt)
                elif t == "link" and not link:
                    link = txt
                elif t in ("pubdate", "date", "published", "updated") and not pub:
                    pub = txt
                elif t in ("description", "summary") and not desc:
                    desc = txt
            if link:
                full_url = urllib.parse.urljoin(base_url, link)
                d = parse_date_string(pub) or date_from_url(full_url)
                posts.append({
                    "title": re.sub(r"\s+", " ", title).strip(),
                    "url": full_url,
                    "published_date": d.isoformat() if d else None,
                    "summary": clean_html_text(desc)[:400],
                    "discovery": "rss",
                })
    elif rtag == "feed":
        for entry in root.iter():
            if _strip_ns(entry.tag) != "entry":
                continue
            title = ""
            link = ""
            pub = ""
            desc = ""
            for ch in entry:
                t = _strip_ns(ch.tag)
                if t == "title" and not title:
                    title = html.unescape((ch.text or "").strip())
                elif t == "link":
                    href = ch.attrib.get("href", "")
                    rel = ch.attrib.get("rel", "alternate")
                    if href and (rel == "alternate" or not link):
                        link = href
                elif t in ("published", "updated") and not pub:
                    pub = (ch.text or "").strip()
                elif t in ("summary", "content") and not desc:
                    desc = (ch.text or "").strip()
            if link:
                full_url = urllib.parse.urljoin(base_url, link)
                d = parse_date_string(pub) or date_from_url(full_url)
                posts.append({
                    "title": re.sub(r"\s+", " ", title).strip(),
                    "url": full_url,
                    "published_date": d.isoformat() if d else None,
                    "summary": clean_html_text(desc)[:400],
                    "discovery": "atom",
                })
    return posts


def clean_html_text(raw_html: str) -> str:
    txt = re.sub(r"(?is)<(script|style|noscript|svg|nav|footer)[^>]*>.*?</\1>", " ", raw_html or "")
    txt = re.sub(r"(?s)<[^>]+>", " ", txt)
    txt = html.unescape(txt)
    return re.sub(r"\s+", " ", txt).strip()


def discover_feed_links_in_html(html_text: str, base_url: str) -> list[str]:
    found: list[str] = []
    for m in re.finditer(r"<link\b[^>]*>", html_text, re.I):
        tag = m.group(0)
        if re.search(r'type=["\']application/(?:rss|atom)\+xml["\']', tag, re.I):
            hm = re.search(r'href=["\']([^"\']+)["\']', tag, re.I)
            if hm:
                u = urllib.parse.urljoin(base_url, html.unescape(hm.group(1)))
                if u not in found:
                    found.append(u)
    return found


def extract_post_metadata_from_html(html_text: str, url: str) -> dict[str, Any]:
    title = ""
    pub_date: date | None = None
    desc = ""

    # 1. JSON-LD BlogPosting / Article / NewsArticle
    for m in re.finditer(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html_text, re.I | re.S):
        try:
            blob = json.loads(m.group(1).strip())
        except Exception:
            continue
        objs = blob if isinstance(blob, list) else ([blob] + blob.get("@graph", []) if isinstance(blob, dict) else [])
        for obj in objs:
            if not isinstance(obj, dict):
                continue
            otype = str(obj.get("@type", "")).lower()
            if any(k in otype for k in ("article", "blogposting", "posting", "webpage")):
                if not title and obj.get("headline"):
                    title = html.unescape(str(obj["headline"])).strip()
                if not pub_date:
                    pub_date = parse_date_string(str(obj.get("datePublished") or obj.get("dateCreated") or ""))
                if not desc and obj.get("description"):
                    desc = html.unescape(str(obj["description"])).strip()

    # 2. Meta tags
    for attr in ("article:published_time", "og:published_time", "publish_date", "date", "DC.date.issued"):
        if pub_date:
            break
        m = re.search(rf'<meta[^>]+(?:property|name)=["\']{re.escape(attr)}["\'][^>]+content=["\']([^"\']+)["\']', html_text, re.I)
        if not m:
            m = re.search(rf'<meta[^>]+content=["\']([^"\']+)["\'][^>]+(?:property|name)=["\']{re.escape(attr)}["\']', html_text, re.I)
        if m:
            pub_date = parse_date_string(m.group(1))

    if not title:
        m = re.search(r'<meta[^>]+property=["\']og:title["\'][^>]+content=["\']([^"\']+)["\']', html_text, re.I)
        if not m:
            m = re.search(r'<meta[^>]+content=["\']([^"\']+)["\'][^>]+property=["\']og:title["\']', html_text, re.I)
        if m:
            title = html.unescape(m.group(1)).strip()
    if not title:
        m = re.search(r"<title[^>]*>(.*?)</title>", html_text, re.I | re.S)
        if m:
            title = clean_html_text(m.group(1))

    if not desc:
        m = re.search(r'<meta[^>]+(?:name|property)=["\'](?:description|og:description)["\'][^>]+content=["\']([^"\']+)["\']', html_text, re.I)
        if m:
            desc = html.unescape(m.group(1)).strip()

    # 3. <time datetime="...">
    if not pub_date:
        for m in re.finditer(r'<time[^>]+datetime=["\']([^"\']+)["\']', html_text, re.I):
            d = parse_date_string(m.group(1))
            if d:
                pub_date = d
                break

    # 4. Date from URL or first 3000 chars of clean text
    if not pub_date:
        pub_date = date_from_url(url)
    if not pub_date:
        head_txt = clean_html_text(html_text)[:3000]
        pub_date = parse_date_string(head_txt)

    return {
        "title": re.sub(r"\s+", " ", title).strip(),
        "published_date": pub_date.isoformat() if pub_date else None,
        "summary": re.sub(r"\s+", " ", desc).strip()[:400],
    }


def url_matches_patterns(url: str, base_netloc: str, patterns: list[str], index_urls: set[str]) -> bool:
    p = urllib.parse.urlparse(url)
    if p.scheme not in ("http", "https"):
        return False
    # Allow same host or apex subdomain match
    host = p.netloc.lower().removeprefix("www.")
    base_host = base_netloc.lower().removeprefix("www.")
    if host != base_host and not host.endswith("." + base_host):
        return False
    clean_u = f"{p.scheme}://{p.netloc}{p.path.rstrip('/')}"
    if clean_u in index_urls:
        return False
    path = p.path or "/"
    if any(ext in path.lower() for ext in (".png", ".jpg", ".jpeg", ".svg", ".css", ".js", ".pdf", ".xml", ".json", ".ico")):
        return False
    if path.rstrip("/").lower().endswith(("/atom", "/rss", "/feed", "/news/security", "/news/policy", "/news/announcements")):
        return False
    if any(seg in path.lower() for seg in ("/tag/", "/tags/", "/category/", "/categories/", "/author/", "/authors/", "/page/", "/search", "/team/", "/changelog/")):
        return False
    if not patterns:
        return len([seg for seg in path.split("/") if seg]) >= 1
    for pat in patterns:
        if pat == "/":
            return len([seg for seg in path.split("/") if seg]) >= 1
        if pat in path and path.rstrip("/") != pat.rstrip("/"):
            return True
    return False


def parse_sitemap_urls(sitemap_url: str, base_netloc: str, patterns: list[str], index_urls: set[str], since: date, depth: int = 0) -> list[tuple[str, date | None]]:
    if depth > 1:
        return []
    st, text, _ = http_get(sitemap_url, timeout=15)
    if st != 200 or not text or is_antibot_response(st, text):
        return []
    try:
        root = ET.fromstring(text.strip().encode("utf-8", errors="ignore"))
    except ET.ParseError:
        return []
    out: list[tuple[str, date | None]] = []
    rtag = _strip_ns(root.tag)
    if rtag == "sitemapindex":
        child_sitemaps = []
        for sm in root.iter():
            if _strip_ns(sm.tag) == "sitemap":
                loc = ""
                for ch in sm:
                    if _strip_ns(ch.tag) == "loc":
                        loc = (ch.text or "").strip()
                if loc:
                    child_sitemaps.append(loc)
        # Prefer blog/post sitemaps, cap at 4 child sitemaps
        child_sitemaps.sort(key=lambda u: (0 if any(k in u.lower() for k in ("blog", "post", "article", "news", "research")) else 1, u))
        for csm in child_sitemaps[:4]:
            out.extend(parse_sitemap_urls(csm, base_netloc, patterns, index_urls, since, depth + 1))
    elif rtag == "urlset":
        for uel in root.iter():
            if _strip_ns(uel.tag) != "url":
                continue
            loc = ""
            lastmod = None
            for ch in uel:
                t = _strip_ns(ch.tag)
                if t == "loc":
                    loc = (ch.text or "").strip()
                elif t == "lastmod":
                    lastmod = parse_date_string((ch.text or "").strip())
            if loc and url_matches_patterns(loc, base_netloc, patterns, index_urls):
                # Keep if lastmod is within window (with 3-day slack) or if lastmod is absent and URL has 2026 date
                u_date = date_from_url(loc)
                eff = lastmod or u_date
                if eff is None or eff >= (since - timedelta(days=3)):
                    out.append((loc, eff))
    return out


def extract_index_links(html_text: str, page_url: str, base_netloc: str, patterns: list[str], index_urls: set[str]) -> list[tuple[str, str, date | None]]:
    found: list[tuple[str, str, date | None]] = []
    seen_u: set[str] = set()
    for m in re.finditer(r'<a\b[^>]*href=["\']([^"\'#]+)["\'][^>]*>(.*?)</a>', html_text, re.I | re.S):
        href = html.unescape(m.group(1).strip())
        full_u = urllib.parse.urljoin(page_url, href)
        p = urllib.parse.urlparse(full_u)
        norm_u = f"{p.scheme}://{p.netloc}{p.path.rstrip('/')}"
        if norm_u in seen_u:
            continue
        if not url_matches_patterns(full_u, base_netloc, patterns, index_urls):
            continue
        seen_u.add(norm_u)
        anchor_text = clean_html_text(m.group(2))
        # Check nearby snippet for a date
        start = max(0, m.start() - 350)
        end = min(len(html_text), m.end() + 350)
        near_date = date_from_url(full_u) or parse_date_string(clean_html_text(html_text[start:end]))
        found.append((full_u, anchor_text[:180], near_date))
    return found


def sweep_single_blog(blog: dict[str, Any], since: date, until: date, max_html_probe: int = 10) -> dict[str, Any]:
    blog_id = blog["id"]
    base_url = blog["url"]
    p_base = urllib.parse.urlparse(base_url)
    origin = f"{p_base.scheme}://{p_base.netloc}"
    patterns = blog.get("post_url_patterns", [])
    index_urls_raw = [base_url] + blog.get("extra_index_urls", [])
    index_urls = {f"{urllib.parse.urlparse(u).scheme}://{urllib.parse.urlparse(u).netloc}{urllib.parse.urlparse(u).path.rstrip('/')}" for u in index_urls_raw}

    result: dict[str, Any] = {
        "id": blog_id,
        "name": blog["name"],
        "group": blog["group"],
        "url": base_url,
        "status": "ok",
        "discovery": None,
        "posts_checked": 0,
        "recent_posts": [],
        "notes": [],
    }

    # 1. Try explicit feeds first
    feed_candidates = list(blog.get("feed_urls", []))
    index_html_cache: dict[str, tuple[int, str]] = {}

    # Also probe the primary index page once (discovers <link rel="alternate"> feeds + detects antibot)
    st0, html0, final0 = http_get(base_url, timeout=18)
    index_html_cache[base_url] = (st0, html0)
    if st0 == 200 and html0 and not is_antibot_response(st0, html0):
        for fl in discover_feed_links_in_html(html0, final0):
            if fl not in feed_candidates:
                feed_candidates.append(fl)

    # Common feed paths if none explicitly configured
    if not feed_candidates:
        for suffix in ("/rss.xml", "/feed.xml", "/atom.xml", "/feed/", "/blog/rss.xml", "/blog/feed.xml"):
            u = urllib.parse.urljoin(origin, suffix)
            if u not in feed_candidates:
                feed_candidates.append(u)

    all_posts: list[dict[str, Any]] = []
    for fu in feed_candidates:
        fst, ftxt, ffinal = http_get(fu, timeout=22, retries=2)
        if fst == 200 and ftxt and not is_antibot_response(fst, ftxt):
            parsed = parse_feed_xml(ftxt, ffinal)
            if parsed:
                result["discovery"] = parsed[0]["discovery"]
                result["feed_url"] = fu
                all_posts = parsed
                break

    # 2. If no feed yielded posts, use HTML index + sitemap fallback
    if not all_posts:
        if is_antibot_response(st0, html0):
            # Try sitemap before giving up (some sites expose sitemap cleanly even if HTML is JS/CF)
            sm_urls = parse_sitemap_urls(f"{origin}/sitemap.xml", p_base.netloc, patterns, index_urls, since)
            if not sm_urls:
                result["status"] = "blocked_antibot"
                result["notes"].append(f"HTTP {st0} anti-bot/challenge detected on {base_url}; skipped without bypassing.")
                return result
        elif st0 != 200:
            result["notes"].append(f"Index {base_url} returned HTTP {st0}")

        candidate_links: dict[str, tuple[str, date | None]] = {}
        # Collect from HTML index pages (using each page's actual/redirected netloc)
        for idx_u in index_urls_raw:
            if idx_u in index_html_cache:
                st, txt = index_html_cache[idx_u]
                final_u = final0 if idx_u == base_url else idx_u
            else:
                st, txt, final_u = http_get(idx_u, timeout=18)
            if st == 200 and txt and not is_antibot_response(st, txt):
                page_netloc = urllib.parse.urlparse(final_u).netloc
                for u, atxt, nd in extract_index_links(txt, final_u, page_netloc, patterns, index_urls):
                    if u not in candidate_links:
                        candidate_links[u] = (atxt, nd)

        # Also check sitemap if few dated links found
        dated_recent = [u for u, (_, d) in candidate_links.items() if d and since <= d <= until]
        if len(dated_recent) == 0:
            for u, d in parse_sitemap_urls(f"{origin}/sitemap.xml", p_base.netloc, patterns, index_urls, since)[:25]:
                if u not in candidate_links:
                    candidate_links[u] = ("", d)
                elif d and candidate_links[u][1] is None:
                    candidate_links[u] = (candidate_links[u][0], d)

        if not candidate_links:
            if st0 == 0:
                result["status"] = "network_error"
            elif st0 != 200:
                result["status"] = f"http_{st0}"
            else:
                result["status"] = "no_posts_extracted"
                result["notes"].append("Index fetched (HTTP 200) but no matching post URLs extracted (likely client-side JS rendered).")
            return result

        result["discovery"] = "html_index+sitemap"
        result["index_links_found"] = len(candidate_links)
        # Prioritize links dated inside window, PLUS top-of-index links (nearby heuristic dates can borrow adjacent cards)
        ordered = list(candidate_links.items())
        in_win = [(u, t, d) for u, (t, d) in ordered if d and since <= d <= until]
        top_index = [(u, t, d) for u, (t, d) in ordered[:max_html_probe]]
        to_probe: list[tuple[str, str, date | None]] = []
        seen_probe: set[str] = set()
        for item in in_win + top_index:
            if item[0] not in seen_probe and len(to_probe) < max_html_probe:
                seen_probe.add(item[0])
                to_probe.append(item)

        for u, anchor_title, hint_date in to_probe:
            pst, phtml, pfinal = http_get(u, timeout=15)
            if pst == 200 and phtml and not is_antibot_response(pst, phtml):
                meta = extract_post_metadata_from_html(phtml, pfinal)
                pub_iso = meta["published_date"] or (hint_date.isoformat() if hint_date else None)
                all_posts.append({
                    "title": meta["title"] or anchor_title or u,
                    "url": pfinal,
                    "published_date": pub_iso,
                    "summary": meta["summary"],
                    "discovery": "html_probe",
                })
            elif hint_date and since <= hint_date <= until:
                all_posts.append({
                    "title": anchor_title or u,
                    "url": u,
                    "published_date": hint_date.isoformat(),
                    "summary": "",
                    "discovery": "html_index_only",
                })

    result["posts_checked"] = len(all_posts)
    seen_urls: set[str] = set()
    for post in all_posts:
        u = post["url"].rstrip("/")
        if u in seen_urls:
            continue
        seen_urls.add(u)
        pd = parse_date_string(post.get("published_date"))
        if pd and since <= pd <= until:
            post["blog_id"] = blog_id
            post["organization"] = blog["name"]
            post["group"] = blog["group"]
            result["recent_posts"].append(post)

    return result


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=Path("config/company_blogs.json"))
    parser.add_argument("--since", type=str, default=None, help="Inclusive start date YYYY-MM-DD (default: 4 days ago)")
    parser.add_argument("--until", type=str, default=None, help="Inclusive end date YYYY-MM-DD (default: today)")
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--max-html-probe", type=int, default=8)
    parser.add_argument("--output", type=Path, default=None, help="Write JSON report to this path")
    args = parser.parse_args(argv)

    today = datetime.now(timezone.utc).date()
    until = date.fromisoformat(args.until) if args.until else today
    since = date.fromisoformat(args.since) if args.since else (until - timedelta(days=4))

    cfg = json.loads(args.config.read_text(encoding="utf-8"))
    blogs = cfg["blogs"]

    results: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(sweep_single_blog, b, since, until, args.max_html_probe): b["id"] for b in blogs}
        for f in as_completed(futs):
            results.append(f.result())

    # Restore config ordering
    order = {b["id"]: i for i, b in enumerate(blogs)}
    results.sort(key=lambda r: order[r["id"]])

    all_recent = [p for r in results for p in r["recent_posts"]]
    all_recent.sort(key=lambda p: (p.get("published_date") or "", p["organization"], p["url"]), reverse=True)

    status_counts: dict[str, int] = {}
    for r in results:
        status_counts[r["status"]] = status_counts.get(r["status"], 0) + 1

    report = {
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "window": {"since": since.isoformat(), "until": until.isoformat()},
        "blogs_total": len(blogs),
        "status_counts": status_counts,
        "recent_posts_count": len(all_recent),
        "recent_posts": all_recent,
        "per_blog": results,
    }

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    print(f"Swept {len(blogs)} blogs for [{since.isoformat()} .. {until.isoformat()}]")
    print(f"Status counts: {status_counts}")
    print(f"Recent posts found: {len(all_recent)}")
    for p in all_recent:
        print(f"  [{p['published_date']}] {p['organization']} ({p['discovery']}) | {p['title'][:85]} | {p['url']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
