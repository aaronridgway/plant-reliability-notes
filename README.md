# Plant Reliability Notes

Practical maintenance and reliability guides for small and mid-sized plants, by Ridgway Resilience.

- Articles: `content/*.md` (front matter: title, description, date)
- Static pages: `pages/`
- Affiliate link swaps: `affiliate_links.json` maps a plain vendor URL prefix to the affiliate URL
- `_archive/`: the contractor finder, taken off the site on 26 December 2026 and not built
- Build: `pip install markdown && python build.py` (outputs `site/`)
- Deploys to GitHub Pages on every push to `main`
