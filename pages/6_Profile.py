import streamlit as st
from modules.ui import apply_theme,sidebar
from modules.i18n import t
st.set_page_config(page_title="Profile · OUTFIT LAB",layout="wide")
apply_theme(); lang=sidebar()
st.title("👤 "+t("profile",lang))
st.write(t("profile_note",lang))
st.markdown("### About OUTFIT LAB")
st.write("A bilingual fashion-tech prototype for wardrobe organization and outfit planning in Mongolia. It prioritizes existing clothes before optional shopping suggestions.")
st.markdown("### Data and privacy")
st.write("Uploaded photos are stored in the app's assets/uploads folder and item details are stored in SQLite. For a public deployment, use persistent storage or cloud object storage; Streamlit Cloud's local filesystem may reset.")
