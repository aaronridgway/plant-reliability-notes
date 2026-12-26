"""Builds the reliability services finder (/contractors/) from contractors/contractors.json.

Listings are compiled only from information each business publishes on its own website.
Every listing carries claim, correct and remove links. To remove a business, delete its
entry from contractors.json and push. To add one, append an entry (same fields).
"""
import html, json, re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).parent
DATA = ROOT / "contractors" / "contractors.json"
INBOX = "admin@ridgwayresilience.com"


def slugify(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def mailto(subject, body=""):
    q = "subject=" + quote(subject)
    if body:
        q += "&body=" + quote(body)
    return f"mailto:{INBOX}?{q}"


EXTRA_CSS = """
.lst{background:#fff;border:1px solid var(--line);border-radius:8px;padding:14px 18px;margin:12px 0}
.lst h3{margin:0 0 2px;font-size:1.1rem}.lst .where{color:var(--muted);font-size:14px;margin:0 0 6px}.lst p{margin:4px 0}
.tags{font-size:13px;color:var(--muted)}.tags span{display:inline-block;border:1px solid var(--line);border-radius:12px;padding:1px 8px;margin:2px 4px 2px 0;background:#f7f9fa}
.lst .act{font-size:13px;margin-top:8px;color:var(--muted)}.lst .act a{color:var(--muted)}
.cats{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:10px;margin:1rem 0}.cats a{display:block;background:#fff;border:1px solid var(--line);border-radius:8px;padding:10px 12px;text-decoration:none}.cats small{display:block;color:var(--muted)}
.filters{display:flex;gap:10px;flex-wrap:wrap;margin:1rem 0}.filters select,.filters input{font:inherit;font-size:15px;padding:6px 8px;border:1px solid var(--line);border-radius:6px;background:#fff}
"""


def listing_html(l, cats):
    tags = "".join(f'<span>{html.escape(cats[c]["name"])}</span>' for c in l["categories"])
    ind = ", ".join(l.get("industries", []))
    name = l["name"]
    acts = (f'<a href="{mailto("Claim listing: " + name, "Business name: " + name + chr(10) + "Your name and role:" + chr(10) + "Business email (same domain as the website):" + chr(10) + "Changes you want:")}">Claim this listing</a> · '
            f'<a href="{mailto("Correct listing: " + name, "What should change:")}">Suggest a correction</a> · '
            f'<a href="{mailto("Remove listing: " + name, "Please remove this listing. Your name and role:")}">Remove</a>')
    data = html.escape(json.dumps({"c": l["categories"], "r": l["serves"], "t": (name + " " + l["summary"] + " " + ind).lower()}))
    return (f'<div class="lst" data-l="{data}"><h3><a href="{html.escape(l["website"])}" rel="noopener" target="_blank">{html.escape(name)}</a></h3>'
            f'<p class="where">Based in {html.escape(l["base"])} · Serves {html.escape(", ".join(l["serves"]))}</p>'
            f'<p>{html.escape(l["summary"])}</p><p class="tags">{tags}</p>'
            f'<p class="tags">Industries: {html.escape(ind)}</p>'
            f'<p class="act">Unclaimed listing, compiled from the business\'s own website. {acts}</p></div>')


def build(OUT, page, SITE):
    d = json.loads(DATA.read_text(encoding="utf-8"))
    cats, listings = d["categories"], sorted(d["listings"], key=lambda l: l["name"].lower())
    style = f"<style>{EXTRA_CSS}</style>"
    base = SITE["base_url"].rstrip("/")
    root = OUT / "contractors"
    root.mkdir()
    urls = ["/contractors/"]
    counts = {k: sum(k in l["categories"] for l in listings) for k in cats}
    catgrid = '<div class="cats">' + "".join(
        f'<a href="/contractors/{k}/">{html.escape(v["name"])}<small>{counts[k]} listed</small></a>' for k, v in cats.items() if counts[k]) + "</div>"
    notice = ('<p class="disclose">Listings are free and unpaid. We compile them from information each business publishes on its own website, '
              'and we don\'t rank, rate or endorse anyone. Check licences, insurance and site inductions yourself. '
              '<a href="/contractors/list-your-business/">Add, claim, correct or remove a listing</a>.</p>')

    def itemlist(ls, path):
        return '<script type="application/ld+json">' + json.dumps({
            "@context": "https://schema.org", "@type": "ItemList", "url": base + path,
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {"@type": "LocalBusiness", "name": l["name"], "url": l["website"],
                                 "address": {"@type": "PostalAddress", "addressLocality": l["base"].split(" (")[0], "addressRegion": "QLD", "addressCountry": "AU"}}}
                                for i, l in enumerate(ls)]}) + "</script>"

    opts_c = "".join(f'<option value="{k}">{html.escape(v["name"])}</option>' for k, v in cats.items() if counts[k])
    opts_r = "".join(f'<option>{html.escape(r)}</option>' for r in d["regions"])
    filt = f"""<div class="filters"><select id="fc"><option value="">All services</option>{opts_c}</select>
<select id="fr"><option value="">All areas</option>{opts_r}</select><input id="fq" type="search" placeholder="Search, e.g. rewind, splicing, PAUT"></div>
<p class="meta" id="fn"></p>"""
    js = """<script>(function(){var c=document.getElementById('fc'),r=document.getElementById('fr'),q=document.getElementById('fq'),n=document.getElementById('fn'),L=[].slice.call(document.querySelectorAll('.lst'));
function f(){var k=0;L.forEach(function(e){var d=JSON.parse(e.getAttribute('data-l'));var ok=(!c.value||d.c.indexOf(c.value)>-1)&&(!r.value||d.r.indexOf(r.value)>-1)&&(!q.value||d.t.indexOf(q.value.toLowerCase())>-1);e.style.display=ok?'':'none';if(ok)k++;});n.textContent=k+' of '+L.length+' businesses';}
[c,r].forEach(function(e){e.onchange=f});q.oninput=f;f();})();</script>"""
    body = (f"<h1>Reliability and maintenance services: Mackay and the Bowen Basin</h1>"
            f"<p>A free finder for specialist maintenance contractors around Mackay, the Bowen Basin and the Whitsundays: condition monitoring, NDT, motor rewinds, pump and hydraulic repairs, conveyor services, shutdown crews and more. Built for maintenance planners, reliability engineers and plant managers at mines, CHPPs, ports and sugar mills.</p>"
            f"{notice}<h2>Browse by service</h2>{catgrid}<h2>All listings</h2>{filt}"
            + "".join(listing_html(l, cats) for l in listings) +
            f'<div class="cta"><strong>Run a maintenance or reliability business in the region?</strong> <a href="/contractors/list-your-business/">Get listed free</a>. It takes one email.</div>' + js)
    (root / "index.html").write_text(page("Maintenance and reliability contractors: Mackay and Bowen Basin",
                                          f"Free finder for {len(listings)} specialist maintenance contractors in Mackay and the Bowen Basin: condition monitoring, NDT, motor rewinds, pumps, hydraulics, conveyors and shutdown crews.",
                                          body, "/contractors/", style + itemlist(listings, "/contractors/")), encoding="utf-8")

    for k, v in cats.items():
        ls = [l for l in listings if k in l["categories"]]
        if not ls:
            continue
        others = " · ".join(f'<a href="/contractors/{o}/">{html.escape(cats[o]["name"])}</a>' for o in cats if o != k and counts[o])
        body = (f'<p class="meta"><a href="/contractors/">Reliability services finder</a></p><h1>{html.escape(v["name"])}: Mackay and the Bowen Basin</h1>'
                f'<p>{v["intro"]}</p>{notice}' + "".join(listing_html(l, cats) for l in ls) +
                f'<div class="cta"><strong>Missing someone?</strong> <a href="{mailto("Add listing: " + v["name"], "Business name:" + chr(10) + "Website:" + chr(10) + "Base town:")}">Suggest a business</a> or <a href="/contractors/list-your-business/">list your own</a>.</div>'
                f'<h2>Other services</h2><p>{others}</p>')
        (root / k).mkdir()
        (root / k / "index.html").write_text(page(f'{v["name"]} in Mackay and the Bowen Basin',
                                                  f'{len(ls)} {v["name"].lower()} providers servicing Mackay, the Bowen Basin and nearby sites. Free, unpaid listings with links to each business.',
                                                  body, f"/contractors/{k}/", style + itemlist(ls, f"/contractors/{k}/")), encoding="utf-8")
        urls.append(f"/contractors/{k}/")

    add = mailto("Add listing", "Business name:" + chr(10) + "Website:" + chr(10) + "Base town or suburb:" + chr(10) + "Areas you service:" + chr(10) + "Services (pick from the categories on the page):" + chr(10) + "Industries:" + chr(10) + "Your name and role:")
    body = (f'<p class="meta"><a href="/contractors/">Reliability services finder</a></p><h1>List, claim, correct or remove a business</h1>'
            f'<h2>Get listed free</h2><p>If you provide maintenance or reliability services to sites in Mackay, the Bowen Basin, the Whitsundays or Central Queensland, a basic listing is free. <a href="{add}">Email your details</a> and we\'ll add you, usually within five business days. We only list businesses with a working website, and we write the summary from what your site says.</p>'
            f'<h2>Claim or correct a listing</h2><p>Use the <em>Claim this listing</em> or <em>Suggest a correction</em> link on the listing. Please send it from an email address on the business\'s own domain so we can tell it\'s you. Claiming is free.</p>'
            f'<h2>Remove a listing</h2><p>Use the <em>Remove</em> link on the listing, or email {INBOX} with the business name. We remove it within five business days, no questions asked, and it won\'t be added again unless you ask.</p>'
            f'<h2>How listings are compiled</h2><p>We only use information a business publishes on its own website: name, base town, areas served and services offered. We don\'t copy other directories, publish personal phone numbers or emails, or rate businesses. There are no reviews on this site. Listings are sorted alphabetically, and nobody pays to be listed or to rank higher.</p>'
            f'<h2>Featured listings</h2><p>Not offered yet. If we add them later they will be clearly labelled as paid, and basic listings will stay free.</p>'
            f'<p>Questions: {INBOX}. Run by Ridgway Resilience, Bucasia QLD. See our <a href="/privacy/">privacy policy</a>.</p>')
    (root / "list-your-business").mkdir()
    (root / "list-your-business" / "index.html").write_text(page("List your business: Mackay maintenance contractor finder",
                                                                 "Add, claim, correct or remove a free listing in the Mackay and Bowen Basin reliability services finder.",
                                                                 body, "/contractors/list-your-business/", style), encoding="utf-8")
    urls.append("/contractors/list-your-business/")
    return urls, len(listings)
