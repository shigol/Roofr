# Roofr interview knowledge base

Senior Director, Product Growth at Roofr (posting: `posting.json`, Greenhouse job 4759540005). Interviews Dec 19-23, 2026.

- `kb/`: every page from the nine Roofr links Eugene sent on 2026-12-18 (blog, product blog, masterclass, help center, academy, case studies, FAQ, G2, reviews, implementation), one markdown file per page with its source URL and any video IDs. Raw captured text, not a live doc.
- `index.json`: one row per page (URL, title, section, video IDs, word count). `videos.json`: YouTube and Loom IDs and the pages that embed them.
- `tools/`: `discover.py` builds the URL list, `crawl.py` saves the pages.
- Roofr publishes its own transcripts for 58 masterclasses; those are inside the masterclass pages. The other videos need captions pulled from a non-cloud connection (YouTube blocks cloud servers).

Missing video captions are pulled on Eugene's Mac into `captions/` (see `tools/mac_captions.md`).
