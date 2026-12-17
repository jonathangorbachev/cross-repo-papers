from __future__ import annotations

from datetime import date
import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import fetch_company_blogs as fcb


class CompanyBlogsWatcherTests(unittest.TestCase):
    def test_config_schema_has_unique_ids_and_valid_urls(self) -> None:
        cfg_path = ROOT / "config" / "company_blogs.json"
        cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
        blogs = cfg["blogs"]
        self.assertGreaterEqual(len(blogs), 45)
        ids = [b["id"] for b in blogs]
        self.assertEqual(len(ids), len(set(ids)))
        for b in blogs:
            self.assertTrue(b["url"].startswith("https://"), b["id"])
            self.assertIn(
                b["group"],
                {
                    "frontier_labs",
                    "rl_env_startups",
                    "eval_data_sandbox_practitioners",
                    "independent_safety_eval",
                },
            )

    def test_parse_rss_feed(self) -> None:
        rss = """<?xml version="1.0" encoding="UTF-8"?>
        <rss version="2.0"><channel><title>Example</title>
          <item>
            <title>Verifiable RL Sandboxes &amp; Rubrics</title>
            <link>https://example.ai/blog/verifiable-rl</link>
            <pubDate>Wed, 16 Dec 2026 15:00:00 GMT</pubDate>
            <description>&lt;p&gt;Benchmarking agent verifiers.&lt;/p&gt;</description>
          </item>
        </channel></rss>"""
        posts = fcb.parse_feed_xml(rss, "https://example.ai/rss.xml")
        self.assertEqual(len(posts), 1)
        self.assertEqual(posts[0]["title"], "Verifiable RL Sandboxes & Rubrics")
        self.assertEqual(posts[0]["published_date"], "2026-12-16")
        self.assertEqual(posts[0]["discovery"], "rss")

    def test_parse_atom_feed(self) -> None:
        atom = """<?xml version="1.0" encoding="utf-8"?>
        <feed xmlns="http://www.w3.org/2005/Atom">
          <title>Lab Feed</title>
          <entry>
            <title>Reward Hacking in Multi-Turn Evals</title>
            <link rel="alternate" href="/blog/reward-hacking"/>
            <published>2026-12-15T12:00:00Z</published>
            <summary>Audit summary.</summary>
          </entry>
        </feed>"""
        posts = fcb.parse_feed_xml(atom, "https://lab.example/atom.xml")
        self.assertEqual(len(posts), 1)
        self.assertEqual(posts[0]["url"], "https://lab.example/blog/reward-hacking")
        self.assertEqual(posts[0]["published_date"], "2026-12-15")
        self.assertEqual(posts[0]["discovery"], "atom")

    def test_extract_post_metadata_from_jsonld_and_meta(self) -> None:
        html_doc = """<!doctype html><html><head>
        <meta property="og:title" content="Fallback Title"/>
        <script type="application/ld+json">
        {"@context":"https://schema.org","@type":"BlogPosting","headline":"Sandboxed RL Environments","datePublished":"2026-12-17T08:00:00Z","description":"Evaluating task verifiers."}
        </script>
        </head><body><p>Body text</p></body></html>"""
        meta = fcb.extract_post_metadata_from_html(html_doc, "https://example.ai/blog/sandbox")
        self.assertEqual(meta["title"], "Sandboxed RL Environments")
        self.assertEqual(meta["published_date"], "2026-12-17")
        self.assertEqual(meta["summary"], "Evaluating task verifiers.")

    def test_antibot_detection(self) -> None:
        self.assertTrue(fcb.is_antibot_response(403, "<title>Just a moment...</title><div id='cf-turnstile'></div>"))
        self.assertTrue(fcb.is_antibot_response(503, "Checking your browser before accessing Cloudflare"))
        self.assertFalse(fcb.is_antibot_response(200, "<html><head><title>Research Blog</title></head><body>Posts</body></html>"))

    def test_date_parsing_variants(self) -> None:
        self.assertEqual(fcb.parse_date_string("Dec 16, 2026"), date(2026, 12, 16))
        self.assertEqual(fcb.parse_date_string("14 December 2026"), date(2026, 12, 14))
        self.assertEqual(fcb.date_from_url("https://metr.org/blog/2026-12-15-eval-audit/"), date(2026, 12, 15))
        self.assertEqual(fcb.date_from_url("https://sky.cs.berkeley.edu/2026/12/14/skyrl/"), date(2026, 12, 14))


if __name__ == "__main__":
    unittest.main()
