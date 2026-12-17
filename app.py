"""Streamlit executive analytics dashboard."""
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st
from src.pipeline import build_processed
from src.analysis import defect_counts
from src.statistics import kruskal_by_defect,chi_square_steel_type,spearman_matrix
from src.cleaning import TARGETS

st.set_page_config(page_title="Steel Quality Analytics",page_icon="🏭",layout="wide")
st.title("Steel Manufacturing Quality & Defect Analysis")
st.caption("UCI Steel Plates Faults • Inspection observations, not complete factory production logs")
@st.cache_data
def load_data():
    path=Path("data/processed/steel_plates_faults_clean.csv")
    if not path.exists(): path=build_processed()
    return pd.read_csv(path)
try:
    df=load_data()
except Exception as exc:
    st.error("Dataset is not available yet. Install requirements and run python -m src.pipeline.")
    st.exception(exc); st.stop()

with st.sidebar:
    st.header("Filters")
    categories=sorted(df["defect_type"].dropna().unique().tolist())
    selected=st.multiselect("Defect category",categories,default=categories)
    thickness=df["Steel_Plate_Thickness"]
    low,high=float(thickness.min()),float(thickness.max())
    selected_range=st.slider("Plate thickness range",low,high,(low,high))
    steel_opts=["All","A300","A400","Other/unknown"]
    steel=st.selectbox("Steel type",steel_opts)
filtered=df[df["defect_type"].isin(selected)].copy()
filtered=filtered[filtered["Steel_Plate_Thickness"].between(*selected_range)]
if steel!="All":
    col={"A300":"TypeOfSteel_A300","A400":"TypeOfSteel_A400"}.get(steel)
    filtered=filtered[filtered[col].eq(1)] if col else filtered[filtered[["TypeOfSteel_A300","TypeOfSteel_A400"]].sum(axis=1).eq(0)]

overview,defects,features,stats_tab,explorer=st.tabs(["Executive overview","Defect analysis","Feature analysis","Statistical insights","Data explorer"])
with overview:
    top_counts=defect_counts(filtered)
    top_name=str(top_counts.index[0]) if len(top_counts) else "—"
    top_count=int(top_counts.iloc[0]) if len(top_counts) else 0
    top_share=100*top_count/len(filtered) if len(filtered) else 0
    a,b,c,d=st.columns(4)
    a.metric("Filtered observations",f"{len(filtered):,}")
    b.metric("Defect categories",filtered["defect_type"].nunique())
    c.metric("Most common defect",top_name, f"{top_count:,} records ({top_share:.2f}%)" if len(filtered) else None)
    d.metric("Median plate thickness",f"{filtered['Steel_Plate_Thickness'].median():.2f}" if len(filtered) else "—")
    st.info("Counts are within the UCI defect-observation sample. They are not defect rates among all manufactured plates.")
    st.plotly_chart(px.bar(defect_counts(filtered).rename_axis("defect_type").reset_index(name="observations"),x="defect_type",y="observations",title="Observed defect categories"),use_container_width=True)
with defects:
    counts=defect_counts(filtered).rename_axis("defect_type").reset_index(name="observations")
    counts["share_pct"]=100*counts["observations"]/max(1,counts["observations"].sum())
    st.plotly_chart(px.bar(counts,x="defect_type",y="observations",color="defect_type",title="Defect count"),use_container_width=True)
    st.dataframe(counts,use_container_width=True)
with features:
    feature=st.selectbox("Measurement",["Steel_Plate_Thickness","Pixels_Areas","X_Perimeter","Y_Perimeter","Sum_of_Luminosity"])
    st.plotly_chart(px.box(filtered,x="defect_type",y=feature,color="defect_type",title=f"{feature} by defect category"),use_container_width=True)
    st.subheader(f"Numerical summary: {feature}")
    summary=filtered.groupby("defect_type")[feature].agg(["count","mean","median","std","min","max"]).round(3)
    st.dataframe(summary,use_container_width=True)
    corr=spearman_matrix(filtered)
    st.plotly_chart(px.imshow(corr,text_auto=".2f",aspect="auto",title="Spearman correlation matrix"),use_container_width=True)
with stats_tab:
    feature=st.selectbox("Kruskal–Wallis feature",["Steel_Plate_Thickness","Pixels_Areas","X_Perimeter","Y_Perimeter"],key="kw_feature")
    st.write("H0: feature distributions are equal across defect categories. H1: at least one differs.")
    st.json(kruskal_by_defect(filtered,feature))
    st.write("Steel type × defect category chi-square test")
    st.json(chi_square_steel_type(filtered))
    st.caption("Statistical association does not establish causation; review sample design and expected cell counts.")
with explorer:
    search=st.text_input("Search rows (string match across visible fields)")
    view=filtered
    if search: view=view[view.astype(str).apply(lambda col: col.str.contains(search,case=False,na=False)).any(axis=1)]
    st.dataframe(view,use_container_width=True,height=420)
    st.download_button("Download filtered CSV",view.to_csv(index=False).encode("utf-8"),"filtered_steel_faults.csv","text/csv")
