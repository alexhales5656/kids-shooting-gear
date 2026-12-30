
from pathlib import Path
from xml.etree.ElementTree import Element, SubElement, tostring
import json

ROOT = Path(__file__).resolve().parent

url = (
    (ROOT / "site-url.txt")
    .read_text(encoding="utf-8")
    .strip()
    .rstrip("/") + "/"
)

metadata = json.loads(
    (ROOT / "content.json").read_text(encoding="utf-8")
)

sitemap = Element(
    "urlset",
    xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
)

entry = SubElement(sitemap, "url")
SubElement(entry, "loc").text = url

(ROOT / "sitemap.xml").write_bytes(
    tostring(
        sitemap,
        encoding="utf-8",
        xml_declaration=True
    )
)

(ROOT / "robots.txt").write_text(
    "User-agent: *\nAllow: /\n",
    encoding="utf-8"
)

llms = (
    "# UK Countryside Clothing Guide\n\n"
    "> Informational guide to outdoor clothing fabrics.\n\n"
    "## Article\n\n"
    f"- [{metadata['title']}]({url}): "
    f"{metadata['description']}\n"
)

for filename in ["llms.txt", "llm.txt"]:
    (ROOT / filename).write_text(
        llms,
        encoding="utf-8"
    )

print("SEO reference files updated successfully.")
