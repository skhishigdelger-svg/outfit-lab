
import streamlit as st

st.set_page_config(
    page_title="OUTFIT LAB",
    page_icon="🎀",
    layout="wide",
    initial_sidebar_state="expanded"
)

print("OUTFIT LAB: Starting...", flush=True)

from modules.database import init_db, count_items, count_saved
from modules.i18n import t
from modules.ui import apply_theme, sidebar


# Initialize database once per app process
@st.cache_resource
def setup_database():
    print("OUTFIT LAB: Initializing database...", flush=True)
    init_db()
    print("OUTFIT LAB: Database ready!", flush=True)
    return True


# Initialize
try:
    setup_database()
except Exception as e:
    st.error("Unable to initialize the database.")
    st.exception(e)
    st.stop()


# Theme and sidebar
try:
    apply_theme()
    lang = sidebar()
except Exception as e:
    st.error("Unable to load the app interface.")
    st.exception(e)
    st.stop()


# Homepage
st.markdown(
    """
    <div class="hero">
        <div class="eyebrow">
            YOUR CLOSET · YOUR STYLE · YOUR RULES
        </div>
        <h1>OUTFIT LAB.</h1>
        <p>Style starts with what you already own.</p>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(f"### {t('welcome', lang)}")
st.write(t("home_intro", lang))


# Dashboard metrics
c1, c2, c3 = st.columns(3)

try:
    with c1:
        st.metric(
            t("wardrobe_items", lang),
            count_items()
        )

    with c2:
        st.metric(
            t("saved_looks", lang),
            count_saved()
        )

    with c3:
        st.metric(
            t("style", lang),
            t("clueless_style", lang)
        )

except Exception as e:
    st.warning("Dashboard statistics could not be loaded.")
    print(f"Statistics error: {e}", flush=True)


# Main navigation
st.markdown("### " + t("start_here", lang))

a, b, c = st.columns(3)

with a:
    st.markdown(
        """
        <div class="feature">
            <h3>01 · My Closet</h3>
            <p>Upload each item, one photo at a time.
            Confirm AI-detected details.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button(
        t("open_wardrobe", lang),
        use_container_width=True
    ):
        st.switch_page("pages/1_My_Closet.py")


with b:
    st.markdown(
        """
        <div class="feature">
            <h3>02 · AI Stylist</h3>
            <p>Build complete looks from your real wardrobe,
            then fill the gaps.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button(
        t("open_stylist", lang),
        use_container_width=True
    ):
        st.switch_page("pages/2_AI_Stylist.py")


with c:
    st.markdown(
        """
        <div class="feature">
            <h3>03 · Fashion Analytics</h3>
            <p>Understand your closet with useful
            interactive insights.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    if st.button(
        t("open_analytics", lang),
        use_container_width=True
    ):
        st.switch_page("pages/5_Fashion_Analytics.py")


# Footer
st.markdown("---")

st.caption(
    "OUTFIT LAB · A fashion-tech project designed "
    "with Mongolia's changing seasons in mind."
)

print("OUTFIT LAB: Homepage loaded successfully!", flush=True)
