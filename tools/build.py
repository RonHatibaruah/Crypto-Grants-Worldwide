"""Pre-render data.json into index.html so search engines and AI crawlers see every
program without running JavaScript, and refresh the structured data and sitemap.
Run after editing data.json:  python3 tools/build.py"""
import json, os, re, html, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = "https://labs.flugelsoft.com/Crypto-Grants-Worldwide/"
D = json.load(open(os.path.join(ROOT, "data.json"), encoding="utf-8"))
e = lambda s: html.escape(str(s or ""), quote=True)
L = {"c": "Confirmed", "u": "Unclear", "p": "Paused"}
safe = lambda u: u if (u or "").startswith("https://") else ""
slug = lambda s: re.sub(r"^-|-$", "", re.sub(r"[^a-z0-9]+", "-", str(s).lower().replace("&", "and")))[:60]
pill = lambda st: " ".join(f'<span class="st {k}">{L[k]}</span>' for k in st.split("/") if k in L)
go = lambda u, label: f'<a class="go" href="{e(u)}" rel="noopener" target="_blank">Apply<span class="vh"> to {e(label)}</span> / details</a>'

def tr(r, cells, st=None):
    u = safe(r.get("apply"))
    first = f'<td><span id="{e(slug(r["name"]))}">{e(r["name"])}</span>{go(u, r["name"]) if u else ""}</td>'
    rest = "".join(f"<td>{e(c)}</td>" for c in cells)
    last = f"<td>{pill(st)}</td>" if st is not None else ""
    return f'<tr data-s="{e(st or "")}">{first}{rest}{last}</tr>'

tables = {
    "t-chains": "".join(tr(r, [r["programs"], r["size"], r["focus"], r["next"]], r["status"]) for r in D["chains"]),
    "t-retro": "".join(tr(r, [r["how"], r["notes"]], r["status"]) for r in D["retro"]),
    "t-accel": "".join(tr(r, [r["terms"], r["format"], r["next"]], r["status"]) for r in D["accel"]),
    "t-hack": "".join(tr(r, [r["prizes"], r["notes"]]) for r in D["hack"]),
}
regions = "".join(
    f'<div class="reg"><h3>{e(g["name"])}</h3><ul>' + "".join(f"<li>{e(i)}</li>" for i in g["items"]) + "</ul>"
    + (('<p class="links">' + " ".join(f'<a class="go" href="{e(u)}" rel="noopener" target="_blank">{e(t)}</a>' for t, u in g["links"] if safe(u)) + "</p>") if g["links"] else "")
    + "</div>" for g in D["regions"])
src = "".join(f'<li><a href="{e(u)}" rel="noopener" target="_blank">{e(t)}</a></li>' for t, u in D["sources"] if safe(u))
faq = "".join(f'<details class="qa" open><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in D["faq"])

upd = datetime.date.fromisoformat(D["updated"])
fmt = lambda d: f"{d.day} {d.strftime('%b %Y')}"
soon = [x for x in D["deadlines"] if 0 <= (datetime.date.fromisoformat(x["date"]) - upd).days <= 120]
soon_html = "".join(
    f'<li><div class="when"><strong>{fmt(datetime.date.fromisoformat(x["date"]))}</strong><span>deadline</span></div><div><b>{e(x["title"])}</b>'
    + ("" if x.get("confirmed") else ' <span class="st u">Reported</span>')
    + f'<p>{e(x["note"])}</p>{go(x["url"], x["title"]) if safe(x.get("url")) else ""}</div></li>' for x in soon
) or '<li class="none">No confirmed deadlines in the next 120 days.</li>'

authors = [{"@type": "Person", "name": "Kalyanjit Hatibaruah", "sameAs": "https://linkedin.com/in/kalyanjit"},
           {"@type": "Person", "name": "Ron Hatibaruah", "sameAs": "https://linkedin.com/in/ronhatibaruah"}]
org = {"@type": "Organization", "@id": "https://labs.flugelsoft.com/#org", "name": "Flugelsoft Labs", "url": "https://labs.flugelsoft.com/",
       "logo": "https://labs.flugelsoft.com/icon-512.png"}
programs = D["chains"] + D["retro"] + D["accel"] + D["hack"]
ld = {"@context": "https://schema.org", "@graph": [
    {"@type": "Article", "@id": URL + "#article", "headline": "Crypto Grants Worldwide 2026: Blockchain Grants, Accelerators & Web3 Funding",
     "description": "Directory of crypto and blockchain startup grants, accelerators, hackathons and government funding programs worldwide, with amounts, next rounds, apply links and deadlines.",
     "url": URL, "mainEntityOfPage": URL, "image": URL + "og-image.png", "inLanguage": "en",
     "datePublished": "2026-12-18", "dateModified": D["updated"], "author": authors, "publisher": org,
     "about": ["Cryptocurrency", "Blockchain", "Startup funding", "Grants", "Startup accelerators", "Web3"]},
    {"@type": "Dataset", "@id": URL + "#data", "name": "Crypto and blockchain grants and startup programs worldwide",
     "description": "Programs with typical funding size, focus, next round, status and official links.", "url": URL,
     "dateModified": D["updated"], "creator": org, "isAccessibleForFree": True,
     "distribution": {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": URL + "data.json"}},
    {"@type": "ItemList", "@id": URL + "#programs", "name": "Crypto grant and accelerator programs", "numberOfItems": len(programs),
     "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": r["name"], "url": URL + "#" + slug(r["name"])} for i, r in enumerate(programs)]},
    {"@type": "FAQPage", "@id": URL + "#faq", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in D["faq"]]},
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Flugelsoft Labs", "item": "https://labs.flugelsoft.com/"},
        {"@type": "ListItem", "position": 2, "name": "Crypto Grants Worldwide", "item": URL}]},
]}

p = os.path.join(ROOT, "index.html")
s = open(p, encoding="utf-8").read()
def put(pattern, inner, s):
    new, n = re.subn(pattern, lambda m: m.group(1) + inner + m.group(2), s, count=1, flags=re.S)
    assert n == 1, pattern
    return new
for tid, rows in tables.items():
    s = put(rf'(<table[^>]*id="{tid}">.*?<tbody>).*?(</tbody>)', rows, s)
s = put(r'(<div class="regions" id="regions">).*?(</div>\s*</div>\s*</section>)', regions, s)
s = put(r'(<ul class="src" id="src">).*?(</ul>)', src, s)
s = put(r'(<div id="faq-list">).*?(</div>\s*</div>\s*</section>)', faq, s)
s = put(r'(<ol class="dl" id="soon-list">).*?(</ol>)', soon_html, s)
s = put(r'(<span id="updated">).*?(</span>)', fmt(upd), s)
s = put(r'(<script type="application/ld\+json" id="ld">).*?(</script>)', json.dumps(ld, ensure_ascii=False).replace("</", "<\\/"), s)
s = put(r'(<meta property="article:modified_time" content=")[^"]*(">)', D["updated"], s)
open(p, "w", encoding="utf-8").write(s)

open(os.path.join(ROOT, "sitemap.xml"), "w").write(f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>{URL}</loc>
    <lastmod>{D["updated"]}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>
  <url>
    <loc>{URL}flugelsoft-labs/</loc>
    <lastmod>{D["updated"]}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
  </url>
</urlset>
''')
print(f"built: {len(programs)} programs, {len(soon)} deadlines, {len(D['faq'])} FAQs")
