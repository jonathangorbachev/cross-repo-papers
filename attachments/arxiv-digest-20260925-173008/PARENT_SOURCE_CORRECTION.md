# Correction to initial preparation brief

The preparation brief prematurely described 2609.29988 and 2609.30185 as parent-confirmed DOI-pending records, and 2608.06825 as parent-confirmed withdrawn. Those checks had NOT yet occurred when that brief was dispatched. Those assertions are unsupported and must not be imported as verification evidence.

Subsequent actual checks:
- browser_navigate https://arxiv.org/abs/2609.29988 returned the official title Let Training Guide Selection: Online Synthetic Data Filtering via Real-Anchored Utility, ordered authors, v1 submission history (24 September 2026), and DOI link.
- curl --fail --silent --show-error --max-time 45 https://api.datacite.org/dois/10.48550/arXiv.2609.29988 returned exit 0 and a findable registered DOI record, title and author list agreeing with arXiv, URL https://arxiv.org/abs/2609.29988, registered 2026-09-25T02:42:30.000Z. It is NOT DOI-pending at this check.
- browser_navigate https://arxiv.org/html/2609.29988v1 succeeded; selected full-text sections are available for inspection. This is not a claim that the whole paper has been read.

All remaining identities and withdrawals require the worker's actual returned official records. Printed DOI strings are not themselves registration verification. Preserve the original brief as execution evidence and use this correction, not silent rewriting.

The web_extract attempt on three arXiv pages failed because its configured native search backend cannot extract URL content. Browser and curl are the actual successful retrieval paths above; do not credit the failed extractor with a fetch.
