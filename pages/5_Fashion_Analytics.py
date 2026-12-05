import streamlit as st, pandas as pd, plotly.express as px
from modules.ui import apply_theme,sidebar
from modules.i18n import t
from modules.database import get_items,get_outfits
st.set_page_config(page_title="Fashion Analytics · OUTFIT LAB",layout="wide")
apply_theme(); lang=sidebar()
st.title("📊 "+t("analytics",lang))
items=get_items(); outfits=get_outfits()
if not items:
    st.info(t("no_items",lang))
else:
    df=pd.DataFrame(items)
    a,b,c=st.columns(3)
    a.metric(t("item_count",lang),len(df))
    b.metric(t("saved_looks",lang),len(outfits))
    c.metric(t("usage",lang),f"{min(100,round(len(set(df['id']))/max(1,len(df))*100))}% catalogued")
    left,right=st.columns(2)
    with left:
        st.subheader(t("category_chart",lang))
        fig=px.bar(df.groupby("category").size().reset_index(name="items"),x="category",y="items",color="category",template="plotly_white")
        st.plotly_chart(fig,use_container_width=True)
    with right:
        st.subheader(t("color_chart",lang))
        fig=px.pie(df,names="color",hole=.48,template="plotly_white")
        st.plotly_chart(fig,use_container_width=True)
    st.subheader("Wardrobe data table")
    st.dataframe(df[["name","category","color","pattern","season","gender","brand"]],use_container_width=True,hide_index=True)
st.caption("Analytics describe the items currently saved in this app. Utilization here means catalogued items, not verified wear frequency.")
