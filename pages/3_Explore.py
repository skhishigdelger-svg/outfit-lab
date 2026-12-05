from pathlib import Path
import streamlit as st
from modules.ui import apply_theme, sidebar
from modules.i18n import t

st.set_page_config(page_title="Explore · OUTFIT LAB", page_icon="🎀", layout="wide")
apply_theme()
lang = sidebar()

ASSET_DIR = Path(__file__).resolve().parents[1] / "assets" / "style_boards"

STYLES = [
    {
        "name": "90s Preppy", "key": "clueless", "image": "preppy.jpg",
        "en": "Playful 1990s campus style: plaid mini skirts, fitted cardigans, crisp shirts, knee-high socks and loafers.",
        "mn": "1990-ээд оны сургуулийн хэв маяг: дөрвөлжин хээтэй мини юбка, кардиган, цагаан цамц, урт оймс, лофер.",
        "pieces": "Plaid skirt · Cardigan · White shirt · Loafers",
        "colors": ["#7A263A", "#E9E2D6", "#27364B", "#5A4638"],
    },
    {
        "name": "Old Money", "key": "old_money", "image": "old_money.jpg",
        "en": "Quiet, polished elegance with tailored trousers, fine knitwear, structured coats and timeless accessories.",
        "mn": "Даруухан тансаг төрх: эсгүүртэй өмд, чанартай сүлжмэл цамц, классик пальто, энгийн гоёл.",
        "pieces": "Tailored trousers · Knitwear · Blazer · Loafers",
        "colors": ["#F0E9DB", "#C7B69C", "#594638", "#22252A"],
    },
    {
        "name": "Coquette", "key": "coquette", "image": "coquette.jpg",
        "en": "Romantic and feminine details: bows, lace, soft cardigans, delicate skirts and ballet flats.",
        "mn": "Романтик, эмэгтэйлэг деталь: тууз, тор, зөөлөн кардиган, юбка, балетк.",
        "pieces": "Bow details · Lace top · Mini skirt · Ballet flats",
        "colors": ["#F2C9D2", "#FFF8F2", "#D9B6A8", "#B98591"],
    },
    {
        "name": "Streetwear", "key": "streetwear", "image": "streetwear.jpg",
        "en": "Relaxed city outfits built around oversized layers, baggy denim, graphic tops and statement sneakers.",
        "mn": "Хотын чөлөөт хэв маяг: сул загварын гадуур хувцас, өргөн жинс, принттэй цамц, содон пүүз.",
        "pieces": "Oversized hoodie · Baggy jeans · Graphic tee · Sneakers",
        "colors": ["#20242A", "#777A7D", "#D8D4CB", "#33465A"],
    },
    {
        "name": "Minimalist", "key": "minimal", "image": "minimalist.jpg",
        "en": "Clean, versatile basics with simple silhouettes, neutral layers and understated accessories.",
        "mn": "Цэвэрхэн, олон янзаар хослох суурь хувцас: энгийн эсгүүр, саармаг өнгө, даруухан гоёл.",
        "pieces": "White shirt · Straight trousers · Neutral knit · Simple bag",
        "colors": ["#F5F1E9", "#C9BDAE", "#77716B", "#242424"],
    },
    {
        "name": "Korean-inspired", "key": "korean", "image": "korean.jpg",
        "en": "Modern Korean-inspired layering with soft knitwear, pleated skirts, oversized blazers and neat accessories.",
        "mn": "Орчин үеийн солонгос хэв маяг: зөөлөн сүлжмэл, плиссе юбка, сул пиджак, цэгцтэй гоёл.",
        "pieces": "Cardigan · Pleated skirt · Oversized blazer · Shoulder bag",
        "colors": ["#B9CBE0", "#E9E3D8", "#514B48", "#25282D"],
    },
]

st.markdown("<div class='eyebrow'>FIND YOUR SIGNATURE LOOK</div>", unsafe_allow_html=True)
st.title("Discover your aesthetic 🎀")
st.write(
    "Explore six style directions, collect outfit inspiration, then send your favourite aesthetic "
    "straight to the AI Stylist."
    if lang == "en" else
    "Зургаан загварын чиглэлтэй танилцаад дуртай төрхөө AI стилист рүү шууд сонгоорой."
)

cols = st.columns(3, gap="large")
for i, style in enumerate(STYLES):
    with cols[i % 3]:
        with st.container(border=True):
            image_path = ASSET_DIR / style["image"]
            if image_path.exists():
                st.image(str(image_path), use_container_width=True)
            st.subheader(style["name"])
            st.write(style["en"] if lang == "en" else style["mn"])
            st.caption(("KEY PIECES · " if lang == "en" else "ГОЛ ХУВЦАС · ") + style["pieces"])
            swatches = "".join(
                f"<span style='display:inline-block;width:19px;height:19px;border-radius:50%;"
                f"background:{color};margin-right:7px;border:1px solid #d8d0c5'></span>"
                for color in style["colors"]
            )
            st.markdown(swatches, unsafe_allow_html=True)
            if st.button(
                "Explore this style →" if lang == "en" else "Энэ загварыг сонгох →",
                key=f"explore_{style['key']}",
                use_container_width=True,
            ):
                st.session_state["selected_aesthetic"] = style["key"]
                st.switch_page("pages/2_AI_Stylist.py")

st.markdown("---")
st.subheader("Make it yours" if lang == "en" else "Өөрийн хэв маягаа бүрдүүлээрэй")
st.write(
    "Save compatible pieces in My Closet. The AI Stylist will build outfit ideas from the clothes you actually own."
    if lang == "en" else
    "Миний шүүгээнд байгаа хувцсаа хадгалаарай. AI стилист таны бодитоор эзэмшдэг хувцсаар хослол санал болгоно."
)
if st.button("Open My Closet →" if lang == "en" else "Миний шүүгээг нээх →"):
    st.switch_page("pages/1_My_Closet.py")
