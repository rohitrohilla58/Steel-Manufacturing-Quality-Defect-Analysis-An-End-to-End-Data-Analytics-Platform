"""Save concise, labeled EDA figures."""
from pathlib import Path
import matplotlib.pyplot as plt
import seaborn as sns
from .analysis import defect_counts
def create_figures(df,output_dir="visualizations"):
    out=Path(output_dir); out.mkdir(parents=True,exist_ok=True); paths=[]
    counts=defect_counts(df)
    fig,ax=plt.subplots(figsize=(10,5)); counts.plot.bar(ax=ax)
    ax.set(title="Observed steel-plate defect categories",xlabel="Defect category",ylabel="Observation count")
    ax.tick_params(axis="x",rotation=35); fig.tight_layout()
    p=out/"defect_category_counts.png"; fig.savefig(p,dpi=160); plt.close(fig); paths.append(p)
    for feature in ["Steel_Plate_Thickness","Pixels_Areas","X_Perimeter","Y_Perimeter"]:
        if feature in df:
            fig,ax=plt.subplots(figsize=(10,5)); sns.boxplot(data=df,x="defect_type",y=feature,ax=ax)
            ax.set(title=f"{feature} by defect category",xlabel="Defect category",ylabel=feature)
            ax.tick_params(axis="x",rotation=35); fig.tight_layout()
            p=out/f"{feature.lower()}_by_defect.png"; fig.savefig(p,dpi=160); plt.close(fig); paths.append(p)
    numeric=df.select_dtypes("number")
    fig,ax=plt.subplots(figsize=(12,9)); sns.heatmap(numeric.corr(method="spearman"),cmap="vlag",center=0,ax=ax)
    ax.set_title("Spearman correlation of numeric source variables"); fig.tight_layout()
    p=out/"spearman_correlation.png"; fig.savefig(p,dpi=160); plt.close(fig); paths.append(p)
    return paths
