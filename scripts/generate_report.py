"""Generate measured findings after running the official dataset acquisition."""
from pathlib import Path
import pandas as pd
from src.pipeline import build_processed
from src.analysis import defect_counts,numeric_summary
from src.statistics import kruskal_by_defect,chi_square_steel_type

def main():
    df=pd.read_csv(build_processed())
    lines=["# Measured dataset findings","",f"- Observations: {len(df):,}",f"- Columns including derived label: {len(df.columns)}","",
           "## Defect observations","", "| Category | Count | Share of defect observations |","|---|---:|---:|"]
    counts=defect_counts(df)
    for label,n in counts.items(): lines.append(f"| {label} | {int(n)} | {100*n/len(df):.2f}% |")
    lines += ["","## Selected numeric summaries","","| Feature | Mean | Median | Std. dev. |","|---|---:|---:|---:|"]
    summary=numeric_summary(df)
    for col in ["Steel_Plate_Thickness","Pixels_Areas","X_Perimeter","Y_Perimeter"]:
        if col in summary.index:
            r=summary.loc[col]; lines.append(f"| {col} | {r['mean']:.3f} | {r['median']:.3f} | {r['std']:.3f} |")
    lines += ["","## Kruskal–Wallis tests","","| Feature | H statistic | p-value | Epsilon-squared |","|---|---:|---:|---:|"]
    for col in ["Steel_Plate_Thickness","Pixels_Areas","X_Perimeter","Y_Perimeter"]:
        if col in df: 
            r=kruskal_by_defect(df,col); lines.append(f"| {col} | {r['statistic']:.5g} | {r['p_value']:.5g} | {r['epsilon_squared']:.5g} |")
    chi=chi_square_steel_type(df)
    lines += ["","## Steel type association",f"- Chi-square: {chi['statistic']:.5g}; df={chi['dof']}; p={chi['p_value']:.5g}; Cramér's V={chi['cramers_v']:.5g}.",
              "","## Interpretation limits","These statistics describe the UCI defect-observation sample. They do not estimate plant defect rates or establish process causality."]
    Path("reports/findings.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print("Wrote reports/findings.md")
if __name__=="__main__": main()
