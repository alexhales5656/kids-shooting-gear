from pathlib import Path
import json
import streamlit as st

ROOT = Path(__file__).resolve().parent
content = json.loads((ROOT / "content.json").read_text(encoding="utf-8"))
st.set_page_config(page_title=content["title"], page_icon="🌿", layout="centered")
st.title(content["title"])
st.caption("UK countryside clothing guide")
st.image(str(ROOT / "static" / "outdoor-layers.png"), caption="Illustrative outdoor clothing and layering fabrics", use_container_width=True)
st.markdown(content["intro"])
for i, section in enumerate(content["sections"]):
    st.header(section["title"])
    for paragraph in section["paragraphs"]:
        st.markdown(paragraph, unsafe_allow_html=True)
    if i == 2:
        st.image(str(ROOT / "static" / "fabric-detail.png"), caption="Illustrative fabric weaves and a reinforced seam", use_container_width=True)

st.divider()
st.header("Fabric selection helper")
st.write("Choose the expected conditions and priority to see a general clothing suggestion.")
weather = st.radio("Expected weather", ["Dry and mild", "Light showers or wind", "Prolonged rain", "Cold and wet"])
priority = st.selectbox("Main priority", ["Comfort", "Abrasion resistance", "Low bulk"])
recommendations = {
    "Dry and mild": "A breathable cotton blend or moisture-wicking synthetic layer.",
    "Light showers or wind": "A flexible water-resistant softshell over a breathable layer.",
    "Prolonged rain": "A waterproof shell with sealed seams over a breathable base layer.",
    "Cold and wet": "A moisture-wicking base layer, insulating fleece and waterproof outer shell."
}
priority_advice = {
    "Comfort": "Check fit, softness and freedom of movement.",
    "Abrasion resistance": "Look for ripstop construction and reinforced high-wear areas.",
    "Low bulk": "Compare lightweight fabrics that allow room for layering."
}
st.info(recommendations[weather] + " " + priority_advice[priority])
st.caption("General clothing guidance, not a product performance certification. The linked collection is a promotional reference. Images are AI-generated illustrations, not actual products.")
