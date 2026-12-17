"""Non-parametric tests with explicit assumptions and interpretable effect sizes."""
from __future__ import annotations
import itertools
import numpy as np
import pandas as pd
from scipy import stats

def kruskal_by_defect(df, feature):
    groups=[g[feature].dropna().to_numpy() for _,g in df.groupby("defect_type") if g[feature].notna().sum()>0]
    if len(groups)<2: return {"feature":feature,"statistic":np.nan,"p_value":np.nan,"epsilon_squared":np.nan,"groups":len(groups)}
    result=stats.kruskal(*groups)
    n=sum(map(len,groups)); k=len(groups)
    eps=max(0.0,(result.statistic-k+1)/(n-k)) if n>k else np.nan
    return {"feature":feature,"statistic":float(result.statistic),"p_value":float(result.pvalue),"epsilon_squared":float(eps),"groups":k}

def chi_square_steel_type(df):
    d=df.copy()
    d["steel_type"]=np.select([d.get("TypeOfSteel_A300",0).eq(1),d.get("TypeOfSteel_A400",0).eq(1)],["A300","A400"],default="Other/unknown")
    table=pd.crosstab(d["steel_type"],d["defect_type"])
    if table.shape[0]<2 or table.shape[1]<2: return {"statistic":np.nan,"p_value":np.nan,"dof":0,"cramers_v":np.nan}
    chi2,p,dof,_=stats.chi2_contingency(table)
    n=table.to_numpy().sum(); denom=min(table.shape)-1
    return {"statistic":float(chi2),"p_value":float(p),"dof":int(dof),"cramers_v":float(np.sqrt(chi2/(n*denom))) if denom>0 and n else np.nan}

def pairwise_mannwhitney(df, feature):
    groups={k:g[feature].dropna().to_numpy() for k,g in df.groupby("defect_type")}
    pairs=[]
    for (a,x),(b,y) in itertools.combinations(groups.items(),2):
        if len(x) and len(y):
            r=stats.mannwhitneyu(x,y,alternative="two-sided")
            pairs.append({"group_a":a,"group_b":b,"u_statistic":float(r.statistic),"p_raw":float(r.pvalue)})
    # Holm step-down family-wise correction
    order=np.argsort([p["p_raw"] for p in pairs]); m=len(pairs); adjusted=[0.0]*m; running=0.0
    for rank,idx in enumerate(order):
        running=max(running,min(1.0,(m-rank)*pairs[idx]["p_raw"])); adjusted[idx]=running
    for i,p in enumerate(pairs): p["p_holm"]=adjusted[i]
    return pd.DataFrame(pairs)

def spearman_matrix(df):
    return df.select_dtypes("number").corr(method="spearman")
