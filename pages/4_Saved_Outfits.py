import streamlit as st, json, os
from modules.ui import apply_theme,sidebar
from modules.i18n import t
from modules.database import get_outfits,get_items
st.set_page_config(page_title="Saved Looks · OUTFIT LAB",layout="wide")
apply_theme(); lang=sidebar()
st.title("💗 "+t("saved_title",lang))
outfits=get_outfits(); items={x["id"]:x for x in get_items()}
if not outfits: st.info(t("no_saved",lang))
for outfit in outfits:
    with st.container(border=True):
        st.subheader(outfit["title"])
        st.caption(f"{outfit['occasion']} · {outfit['aesthetic']}")
        ids=json.loads(outfit["item_ids"])
        cols=st.columns(min(4,max(1,len(ids))))
        for i,item_id in enumerate(ids):
            item=items.get(item_id)
            if item:
                with cols[i%len(cols)]:
                    if item["image_path"] and os.path.exists(item["image_path"]): st.image(item["image_path"],use_container_width=True)
                    st.write(item["name"])
        addons=json.loads(outfit["add_ons"])
        if addons: st.caption("Optional add-ons: "+", ".join(addons))
