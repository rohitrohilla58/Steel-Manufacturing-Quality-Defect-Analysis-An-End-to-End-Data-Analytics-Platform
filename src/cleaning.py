"""Conservative validation and preparation; legitimate observations are retained."""
from __future__ import annotations
import pandas as pd
TARGETS=["Pastry","Z_Scratch","K_Scatch","Stains","Dirtiness","Bumps","Other_Faults"]
def validate_frame(df:pd.DataFrame)->dict:
    missing=[c for c in TARGETS if c not in df.columns]
    if missing: raise ValueError(f"Missing target columns: {missing}")
    if df.empty: raise ValueError("Dataset is empty.")
    return {"rows":len(df),"columns":len(df.columns),"missing_cells":int(df.isna().sum().sum()),"duplicate_rows":int(df.duplicated().sum())}
def prepare_frame(df:pd.DataFrame)->pd.DataFrame:
    validate_frame(df); out=df.copy()
    for col in TARGETS:
        out[col]=pd.to_numeric(out[col],errors="raise").fillna(0).astype("int8")
        if not out[col].isin([0,1]).all(): raise ValueError(f"{col} is not binary.")
    active=out[TARGETS].sum(axis=1)
    out["defect_type"]=out[TARGETS].idxmax(axis=1).where(active.eq(1),"Multiple").where(active.ne(0),"Unlabelled")
    return out
def iqr_outlier_flags(df:pd.DataFrame)->pd.DataFrame:
    num=df.select_dtypes(include="number"); flags=pd.DataFrame(index=df.index)
    for col in num:
        q1,q3=num[col].quantile([.25,.75]); spread=q3-q1
        flags[f"{col}_outlier"]=(num[col]<q1-1.5*spread)|(num[col]>q3+1.5*spread)
    return flags
