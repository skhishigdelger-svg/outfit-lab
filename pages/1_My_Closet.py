import streamlit as st, os, uuid
from PIL import Image
from config import UPLOAD_DIR
from modules.ui import apply_theme,sidebar
from modules.i18n import t
from modules.database import get_items,add_item,delete_item
from modules.recognition import local_detect,vision_detect
st.set_page_config(page_title="My Closet · OUTFIT LAB",layout="wide")
apply_theme(); lang=sidebar()
st.title("🎀 "+t("closet_title",lang)); st.write(t("closet_desc",lang))
st.info(t("how_detect",lang))
uploaded=st.file_uploader(t("upload",lang),type=["jpg","jpeg","png","webp"])
if uploaded:
    image=Image.open(uploaded).convert("RGB")
    st.image(image,width=260)
    if st.button(t("detect",lang)):
        detected=vision_detect(uploaded.getvalue(),uploaded.name) or local_detect(image,uploaded.name)
        st.session_state["detected"]=detected
        st.session_state["upload_bytes"]=uploaded.getvalue()
        st.session_state["upload_name"]=uploaded.name
if "detected" in st.session_state:
    d=st.session_state["detected"]
    st.subheader(t("confirm",lang))
    cats=["tops","bottoms","dresses","outerwear","shoes","bags","accessories","other"]
    colors=["black","white","cream","beige","brown","gray","blue","navy","red","pink","yellow","green","purple","multicolor"]
    patterns=["plain","striped","plaid","floral","graphic","other_pattern"]
    seasons=["spring","summer","autumn","winter","all_season"]
    genders=["women","men","all"]
    with st.form("confirm_item"):
        name=st.text_input(t("item_name",lang),d.get("name","New item"))
        category=st.selectbox(t("category",lang),cats,index=cats.index(d.get("category","tops")) if d.get("category") in cats else 0,format_func=lambda x:t(x,lang))
        color=st.selectbox(t("color",lang),colors,index=colors.index(d.get("color","black")) if d.get("color") in colors else 0,format_func=lambda x:t(x,lang))
        pattern=st.selectbox(t("pattern",lang),patterns,index=patterns.index(d.get("pattern","plain")) if d.get("pattern") in patterns else 0,format_func=lambda x:t(x,lang))
        season=st.selectbox(t("season",lang),seasons,index=seasons.index(d.get("season","all_season")) if d.get("season") in seasons else 4,format_func=lambda x:t(x,lang))
        gender=st.selectbox(t("gender",lang),genders,index=genders.index(d.get("gender","all")) if d.get("gender") in genders else 2,format_func=lambda x:t(x,lang))
        brand=st.text_input(t("brand",lang),d.get("brand",""))
        notes=st.text_input(t("notes",lang),d.get("notes",""))
        submitted=st.form_submit_button(t("save",lang))
    if submitted:
        os.makedirs(UPLOAD_DIR,exist_ok=True)
        path=os.path.join(UPLOAD_DIR,f"{uuid.uuid4().hex}.jpg")
        Image.open(__import__("io").BytesIO(st.session_state["upload_bytes"])).convert("RGB").save(path,quality=90)
        add_item({"name":name,"category":category,"color":color,"pattern":pattern,"season":season,"gender":gender,"brand":brand,"notes":notes,"image_path":path})
        del st.session_state["detected"]; del st.session_state["upload_bytes"]; del st.session_state["upload_name"]
        st.success(t("saved",lang)); st.rerun()
st.markdown("---"); st.subheader(t("items",lang))
items=get_items()
if not items: st.info(t("no_items",lang))
else:
    cols=st.columns(4)
    for i,item in enumerate(items):
        with cols[i%4]:
            if item["image_path"] and os.path.exists(item["image_path"]): st.image(item["image_path"],use_container_width=True)
            st.markdown(f"**{item['name']}**")
            st.caption(f"{t(item['category'],lang)} · {t(item['color'],lang)} · {t(item['pattern'],lang)}")
            if st.button(t("delete",lang),key=f"del_{item['id']}"):
                delete_item(item["id"]); st.rerun()
