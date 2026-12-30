"""Build the static site after setting its actual public URL in site-url.txt."""
from pathlib import Path
from html import escape
import json
from xml.etree.ElementTree import Element, SubElement, tostring

root = Path(__file__).resolve().parent
d = json.loads((root / 'content.json').read_text(encoding='utf-8'))
base = (root / 'site-url.txt').read_text().strip().rstrip('/') + '/'
title, desc = escape(d['title']), escape(d['description'])
url = escape(base, quote=True)
schema = {
    "@context": "https://schema.org", "@type": "Article",
    "headline": d["title"], "description": d["description"],
    "inLanguage": "en-GB", "mainEntityOfPage": base,
    "image": [base + "static/outdoor-layers.png", base + "static/fabric-detail.png"]
}
body = ''
for i, s in enumerate(d['sections']):
    body += '<section><h2>' + escape(s['title']) + '</h2>' + ''.join('<p>' + p + '</p>' for p in s['paragraphs']) + '</section>\n'
    if i == 2:
        body += '<figure><img src="static/fabric-detail.png" alt="Close view of outdoor fabric weaves and a reinforced seam" loading="lazy"><figcaption>Fabric construction and stitching. AI-generated illustration.</figcaption></figure>'
html = f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{url}static/outdoor-layers.png">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
<link rel="stylesheet" href="style.css">
</head>
<body>
<header class="masthead"><div>COUNTRYSIDE CLOTHING GUIDE <span>• UK</span></div></header>
<main><article>
<header><p class="kicker">Fabric &amp; garment care</p><h1>{title}</h1><p class="intro">{escape(d['intro'])}</p></header>
<figure><img src="static/outdoor-layers.png" alt="Olive and tan outdoor jackets and folded fleece on a wooden bench" fetchpriority="high"><figcaption>Illustrative outdoor clothing layers. AI-generated image.</figcaption></figure>
{body}
<aside><strong>Disclosure:</strong> The linked clothing collection is a promotional reference. Images are illustrative, not photographs of actual products from the retailer.</aside>
</article></main><footer>UK countryside clothing guide</footer>
</body></html>"""
(root/'index.html').write_text(html, encoding='utf-8')
sitemap = Element('urlset', xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
SubElement(SubElement(sitemap, 'url'), 'loc').text = base
(root/'sitemap.xml').write_bytes(tostring(sitemap, encoding='utf-8', xml_declaration=True))
(root/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {base}sitemap.xml\n', encoding='utf-8')
llms = f"# UK Countryside Clothing Guide\n\n> Independent-style educational guide to choosing fabrics and maintaining outdoor clothing; includes a disclosed promotional reference.\n\n## Article\n\n- [{d['title']}]({base}): {d['description']}\n"
for name in ('llms.txt', 'llm.txt'):
    (root/name).write_text(llms, encoding='utf-8')
