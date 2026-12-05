import streamlit as st
from modules.database import init_db
from modules.i18n import t
from modules.ui import apply_theme, sidebar
st.set_page_config(page_title="OUTFIT LAB", page_icon="🎀", layout="wide", initial_sidebar_state="expanded")
init_db()
apply_theme()
lang=sidebar()
st.markdown('<div class="hero"><div class="eyebrow">YOUR CLOSET · YOUR STYLE · YOUR RULES</div><h1>OUTFIT LAB.</h1><p>Style starts with what you already own.</p></div>', unsafe_allow_html=True)
st.markdown(f"### {t('welcome',lang)}")
st.write(t("home_intro",lang))
c1,c2,c3=st.columns(3)
with c1:
    st.metric(t("wardrobe_items",lang), __import__("modules.database",fromlist=["count_items"]).count_items())
with c2:
    st.metric(t("saved_looks",lang), __import__("modules.database",fromlist=["count_saved"]).count_saved())
with c3:
    st.metric(t("style",lang), t("clueless_style",lang))
st.markdown("### "+t("start_here",lang))
a,b,c=st.columns(3)
with a:
    st.markdown('<div class="feature"><h3>01 · My Closet</h3><p>Upload each item, one photo at a time. Confirm AI-detected details.</p></div>',unsafe_allow_html=True)
    if st.button(t("open_wardrobe",lang),use_container_width=True): st.switch_page("pages/1_My_Closet.py")
with b:
    st.markdown('<div class="feature"><h3>02 · AI Stylist</h3><p>Build complete looks from your real wardrobe, then fill the gaps.</p></div>',unsafe_allow_html=True)
    if st.button(t("open_stylist",lang),use_container_width=True): st.switch_page("pages/2_AI_Stylist.py")
with c:
    st.markdown('<div class="feature"><h3>03 · Fashion Analytics</h3><p>Understand your closet with useful interactive insights.</p></div>',unsafe_allow_html=True)
    if st.button(t("open_analytics",lang),use_container_width=True): st.switch_page("pages/5_Fashion_Analytics.py")
st.markdown("---")
st.caption("OUTFIT LAB · A fashion-tech project designed with Mongolia's changing seasons in mind.")
