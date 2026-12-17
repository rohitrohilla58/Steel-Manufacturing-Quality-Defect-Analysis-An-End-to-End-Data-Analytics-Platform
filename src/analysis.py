"""Reusable descriptive and exploratory analytics."""
import pandas as pd
from .cleaning import TARGETS
def defect_counts(df):
    if "defect_type" in df: return df["defect_type"].value_counts()
    return df[TARGETS].sum().sort_values(ascending=False)
def numeric_summary(df):
    n=df.select_dtypes(include="number")
    return n.describe().T.assign(median=n.median(),variance=n.var(),iqr=n.quantile(.75)-n.quantile(.25))
def defect_feature_summary(df,feature):
    if feature not in df or "defect_type" not in df: raise ValueError("Feature and defect_type must exist.")
    return df.groupby("defect_type")[feature].agg(["count","mean","median","std","min","max"]).sort_values("count",ascending=False)
