
from pathlib import Path
from html import unescape
import json
import re
import streamlit as st

ROOT = Path(__file__).resolve().parent

metadata = json.loads(
    (ROOT / "content.json").read_text(encoding="utf-8")
)

st.set_page_config(
    page_title=metadata["title"],
    page_icon="🌿",
    layout="centered"
)

st.title(metadata["title"])

st.text(metadata["description"])

html_content = (ROOT / "index.html").read_text(
    encoding="utf-8"
)

article = html_content.split(
    "<!-- ARTICLE_START -->", 1
)[1].split(
    "<!-- ARTICLE_END -->", 1
)[0]

sections = re.split(
    r"(<figure>.*?</figure>)",
    article,
    flags=re.DOTALL
)

for section in sections:
    section = section.strip()

    if not section:
        continue

    if section.startswith("<figure>"):
        image_match = re.search(
            r'<img[^>]+src="([^"]+)"',
            section
        )

        caption_match = re.search(
            r"<figcaption>(.*?)</figcaption>",
            section,
            flags=re.DOTALL
        )

        if image_match:
            image_path = ROOT / image_match.group(1)

            caption = (
                unescape(caption_match.group(1))
                if caption_match else None
            )

            if image_path.is_file():
                st.image(
                    str(image_path),
                    caption=caption,
                    use_container_width=True
                )
    else:
        st.markdown(
            section,
            unsafe_allow_html=True
        )
