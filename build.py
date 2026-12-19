"""Builds the static site from content/*.md into ./site.

Usage: python build.py [output_dir]
Edit SITE below for name and base URL. Edit affiliate_links.json to swap a plain
vendor URL for an affiliate URL once a program approves you: any link whose URL
starts with a key in that file is rewritten and marked rel="sponsored".
"""
import json, re, sys, shutil, datetime, html
from pathlib import Path
import markdown
import contractors_build

ROOT = Path(__file__).parent
OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "site"
SITE = {
    "name": "Plant Reliability Notes",
    "tagline": "Practical maintenance and reliability guides for small and mid-sized plants",
    "base_url": "https://guides.ridgwayresilience.com",
    "path_prefix": "",  # custom domain serves from root
    "author": "Aaron Ridgway, Ridgway Resilience",
    "store": "https://ridgwayresilience.gumroad.com",
    "newsletter": "https://ridgwayresilience.substack.com",
    "linelog": "https://linelog.ridgwayresilience.com",
}
AFF = json.loads((ROOT / "affiliate_links.json").read_text()) if (ROOT / "affiliate_links.json").exists() else {}

CSS = """
:root{--ink:#1d2430;--muted:#5b6677;--line:#dde2e8;--accent:#0b5d7a;--bg:#fbfbfa}
*{box-sizing:border-box}body{margin:0;font:17px/1.65 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:var(--ink);background:var(--bg)}
header,footer{border-bottom:1px solid var(--line);background:#fff}footer{border-top:1px solid var(--line);border-bottom:0;margin-top:4rem;font-size:14px;color:var(--muted)}
.wrap{max-width:760px;margin:0 auto;padding:0 20px}header .wrap{display:flex;justify-content:space-between;align-items:center;padding:14px 20px;flex-wrap:wrap;gap:8px}
.brand{font-weight:700;color:var(--ink);text-decoration:none}nav a{margin-left:16px;color:var(--muted);text-decoration:none;font-size:15px}
a{color:var(--accent)}h1{font-size:2rem;line-height:1.25;margin:2rem 0 .5rem}h2{margin-top:2.2rem;font-size:1.35rem}
.meta{color:var(--muted);font-size:14px}.disclose{background:#f1f5f7;border-left:3px solid var(--accent);padding:10px 14px;font-size:14px;color:var(--muted);margin:1.2rem 0}
table{border-collapse:collapse;width:100%;margin:1rem 0;font-size:15px;display:block;overflow-x:auto}th,td{border:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}th{background:#f3f5f7}
.card{display:block;background:#fff;border:1px solid var(--line);border-radius:8px;padding:16px 18px;margin:14px 0;text-decoration:none;color:var(--ink)}.card h3{margin:0 0 4px;color:var(--accent)}.card p{margin:0;color:var(--muted);font-size:15px}
.cta{background:#fff;border:1px solid var(--line);border-radius:8px;padding:16px 18px;margin:2rem 0}
"""

def page(title, desc, body, path, extra_head=""):
    canon = SITE["base_url"].rstrip("/") + path
    out = f"""<!DOCTYPE html>
<html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}"><meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:type" content="article"><meta property="og:url" content="{canon}">
<style>{CSS}</style>{extra_head}</head><body>
<header><div class="wrap"><a class="brand" href="/">{SITE['name']}</a><nav><a href="/">Guides</a><a href="/maintenance-benchmark/">Benchmark</a><a href="/contractors/">Contractors</a><a href="{SITE['store']}">Templates</a><a href="{SITE['newsletter']}">Newsletter</a><a href="/about/">About</a></nav></div></header>
<main class="wrap">{body}</main>
<footer><div class="wrap"><p>{SITE['name']} is written by {SITE['author']}. Some links are affiliate links: if you buy through them we may earn a commission at no extra cost to you. <a href="/disclosure/">Disclosure</a> · <a href="/privacy/">Privacy</a></p><p>Get one practical plant performance idea a week: <a href="{SITE['newsletter']}">subscribe to Plant Performance Weekly</a> (free). Or take the <a href="https://www.ridgwayresilience.com/pm-self-check">free PM program self-check (3 minutes)</a>, or <a href="/maintenance-benchmark/">benchmark your maintenance KPIs</a>.</p></div></footer>
</body></html>"""
    return re.sub(r'href="/(?!/)', 'href="' + SITE["path_prefix"] + '/', out)

def parse(md_path):
    raw = md_path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", raw, re.S)
    meta = dict(l.split(": ", 1) for l in m.group(1).splitlines() if ": " in l)
    return meta, m.group(2)

def rewrite_links(h):
    def fix(m):
        url = m.group(1)
        if url.startswith("/") or url.startswith("#"):
            return m.group(0)
        rel = "sponsored noopener" if "amazon.com.au" in url else "noopener"
        for k, v in AFF.items():
            if url.startswith(k):
                url, rel = v, "sponsored noopener"
                break
        return f'<a href="{url}" rel="{rel}" target="_blank"'
    return re.sub(r'<a href="([^"]+)"', fix, h)

def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    md = markdown.Markdown(extensions=["tables"])
    posts = []
    for p in sorted((ROOT / "content").glob("*.md")):
        meta, body = parse(p)
        slug = p.stem
        md.reset()
        content = rewrite_links(md.convert(body))
        date = meta.get("date", "")
        d = datetime.date.fromisoformat(date).strftime("%-d %B %Y") if date else ""
        ld = json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": meta["title"], "description": meta["description"],
                         "datePublished": date, "author": {"@type": "Person", "name": "Aaron Ridgway"}})
        art = f"""<article><h1>{html.escape(meta['title'])}</h1><p class="meta">By {SITE['author']} · {d}</p>
<p class="disclose">This guide may contain affiliate links. If you buy through them we may earn a commission at no extra cost to you. Links to our own templates are marked as ours. <a href="/disclosure/">How we make money</a>.</p>
{content}
<div class="cta"><strong>Want the templates?</strong> The <a href="{SITE['store']}/l/plant-performance-toolkit">Plant Performance Toolkit</a> bundles our OEE calculator, PM schedule builder and shutdown planning pack. Excel, no macros.</div>
<div class="cta"><strong>One practical idea a week.</strong> <a href="{SITE['newsletter']}">Plant Performance Weekly</a> is a short email for maintenance and production leads: one problem, one fix you can try on Monday. Start with the free <a href="{SITE['newsletter']}/p/12-checks-that-show-where-your-plant">12 checks that show where your plant is losing money</a>.
<iframe src="{SITE['newsletter']}/embed" width="100%" height="150" style="border:1px solid #EEE;background:white;max-width:480px;margin-top:10px" frameborder="0" scrolling="no" title="Subscribe to Plant Performance Weekly"></iframe>
<p style="margin:8px 0 0">Tracking OEE by shift? <a href="{SITE['linelog']}">LineLog</a> is a free downtime and OEE tracker for one line.</p></div></article>"""
        (OUT / slug).mkdir()
        (OUT / slug / "index.html").write_text(page(meta["title"], meta["description"], art, f"/{slug}/",
                                                    f'<script type="application/ld+json">{ld}</script>'), encoding="utf-8")
        posts.append((date, slug, meta))
    posts.sort(reverse=True)
    cards = "".join(f'<a class="card" href="/{s}/"><h3>{html.escape(m["title"])}</h3><p>{html.escape(m["description"])}</p></a>' for _, s, m in posts)
    home = f"<h1>{SITE['name']}</h1><p>{SITE['tagline']}. Written by a maintenance and plant performance consultant, for maintenance leads, reliability engineers and plant managers who need something that works on Monday.</p><a class=\"card\" href=\"/maintenance-benchmark/\"><h3>Free tool: benchmark your maintenance KPIs</h3><p>Enter up to 8 KPIs and see how they compare with published targets, plus the one thing to fix first. 5 minutes, runs in your browser.</p></a>{cards}<div class='cta'><strong>Need a contractor in Mackay or the Bowen Basin?</strong> The <a href='/contractors/'>reliability services finder</a> lists condition monitoring, NDT, motor rewind, pump, hydraulic, conveyor and shutdown providers. Free listings.</div>"
    (OUT / "index.html").write_text(page(SITE["name"] + ": maintenance and reliability guides", SITE["tagline"], home, "/"), encoding="utf-8")
    for slug in ("about", "disclosure", "privacy"):
        meta, body = parse(ROOT / "pages" / f"{slug}.md")
        md.reset()
        (OUT / slug).mkdir()
        (OUT / slug / "index.html").write_text(page(meta["title"], meta["description"], f"<h1>{html.escape(meta['title'])}</h1>" + rewrite_links(md.convert(body)), f"/{slug}/"), encoding="utf-8")
    tools = []
    for t in sorted((ROOT / "tools").glob("*.html")) if (ROOT / "tools").exists() else []:
        raw = t.read_text(encoding="utf-8")
        m = re.match(r"<!--\n(.*?)\n-->\n(.*)", raw, re.S)
        meta = dict(l.split(": ", 1) for l in m.group(1).splitlines() if ": " in l)
        (OUT / t.stem).mkdir()
        (OUT / t.stem / "index.html").write_text(page(meta["title"], meta["description"], m.group(2), f"/{t.stem}/"), encoding="utf-8")
        tools.append(t.stem)
    base = SITE["base_url"].rstrip("/")
    c_urls, n_c = contractors_build.build(OUT, page, SITE)
    urls = ["/"] + [f"/{s}/" for s in tools] + [f"/{s}/" for _, s, _ in posts] + ["/about/", "/disclosure/", "/privacy/"] + c_urls
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
                                     "".join(f"<url><loc>{base}{u}</loc></url>" for u in urls) + "</urlset>", encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n")
    (OUT / "404.html").write_text(page("Page not found", "Page not found", '<h1>Page not found</h1><p><a href="/">Back to the guides</a></p>', "/404.html"), encoding="utf-8")
    print(f"Built {len(posts)} articles and {n_c} contractor listings into {OUT}")

if __name__ == "__main__":
    main()
