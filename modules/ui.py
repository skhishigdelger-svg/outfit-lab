import streamlit as st
from modules.i18n import t
def apply_theme():
    st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700;800&display=swap');
    html,body,[class*="css"]{font-family:'DM Sans',sans-serif}
    .stApp{background:#fbf8f1;color:#302a29}
    [data-testid="stSidebar"]{background:#f5e6a8}
    h1,h2,h3{color:#302a29}
    h1{font-family:'Playfair Display',serif!important}
    .hero{background:linear-gradient(120deg,#f5e6a8 0%,#f4bfcb 48%,#171717 100%);padding:2.3rem 2.5rem;border-radius:24px;margin-bottom:1.4rem}
    .hero h1{font-size:3.6rem;margin:.15rem 0;color:#171717}
    .hero p{font-size:1.1rem;margin:0;color:#171717}
    .eyebrow{letter-spacing:.22em;font-size:.72rem;font-weight:700}
    .feature{background:#fffdf8;border:1px solid #eee3d5;padding:1.25rem;border-radius:18px;min-height:135px}
    .feature h3{font-family:'Playfair Display',serif}
    div[data-testid="stMetric"]{background:#fffdf8;border:1px solid #eee3d5;padding:1rem;border-radius:16px}
    .stButton>button{border-radius:999px;border:1px solid #302a29;background:#302a29;color:white;font-weight:600}
    .stButton>button:hover{background:#d98fa2;color:#302a29;border-color:#d98fa2}
    [data-testid="stFileUploader"]{background:#fffdf8;border:1px dashed #d6b6a7;border-radius:16px;padding:1rem}
    </style>""",unsafe_allow_html=True)
def sidebar():
    with st.sidebar:
        st.markdown("# OUTFIT LAB 🎀")
        st.caption("YOUR PERSONAL STYLE STUDIO")
        lang=st.selectbox(t("language","en"),["English","Монгол"],index=0)
        lang="mn" if lang=="Монгол" else "en"
        st.session_state["lang"]=lang
        st.markdown("---")
        st.markdown("**STYLE NOTE**")
        st.caption("Inspired by 90s preppy fashion, playful color and your real-life closet.")
        st.markdown("---")
        st.caption("Built for fashion discovery in Mongolia.")
    return lang
def get_lang():
    return st.session_state.get("lang","en")
