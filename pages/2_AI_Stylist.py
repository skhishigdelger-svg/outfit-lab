import streamlit as st, os
from modules.ui import apply_theme,sidebar
from modules.i18n import t
from modules.database import get_items,save_outfit
from modules.styling import generate
st.set_page_config(page_title="AI Stylist · OUTFIT LAB",layout="wide")
apply_theme(); lang=sidebar()
st.title("✨ "+t("stylist_title",lang))
st.write(t("recommendation_note",lang))
items=get_items()
with st.form("style_form"):
    c1,c2=st.columns(2)
    with c1:
        occasion=st.selectbox(t("occasion",lang),["casual","university","work","date","party","travel","sport"],format_func=lambda x:t(x,lang))
        aesthetic_options=["clueless","old_money","minimal","streetwear","coquette","smart","korean"]
        selected_aesthetic=st.session_state.pop("selected_aesthetic", None)
        default_aesthetic_index=aesthetic_options.index(selected_aesthetic) if selected_aesthetic in aesthetic_options else 0
        aesthetic=st.selectbox(t("aesthetic",lang),aesthetic_options,index=default_aesthetic_index,format_func=lambda x:t(x,lang))
    with c2:
        gender=st.selectbox(t("gender",lang),["all","women","men"],format_func=lambda x:t(x,lang))
        temp=st.slider(t("weather",lang),-35,35,12,format="%d °C")
    go=st.form_submit_button(t("generate",lang),use_container_width=True)
if go:
    filtered=[x for x in items if x["gender"] in ("all",gender) or gender=="all"]
    looks=generate(filtered,aesthetic,occasion,temp)
    st.session_state["looks"]=looks
    st.session_state["look_meta"]={"occasion":occasion,"aesthetic":aesthetic}
if "looks" in st.session_state:
    st.subheader(t("outfit_results",lang))
    looks=st.session_state["looks"]
    if not looks: st.warning(t("need_items",lang))
    for n,look in enumerate(looks,1):
        with st.container(border=True):
            st.markdown(f"### LOOK {n:02d} · {look['score']} style points")
            st.caption(t("owned",lang))
            cols=st.columns(min(4,len(look["items"])))
            for j,item in enumerate(look["items"]):
                with cols[j]:
                    if item["image_path"] and os.path.exists(item["image_path"]): st.image(item["image_path"],use_container_width=True)
                    st.write(item["name"]); st.caption(f"{t(item['category'],lang)} · {t(item['color'],lang)}")
            st.caption(t("missing",lang))
            st.write(" · ".join(look["addons"]) if look["addons"] else "Your look is complete!")
            if st.button(t("save_look",lang),key=f"save_{n}"):
                meta=st.session_state["look_meta"]
                save_outfit(f"Look {n:02d}",meta["occasion"],meta["aesthetic"],[x["id"] for x in look["items"]],look["addons"])
                st.success(t("saved",lang))
