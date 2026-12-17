# Visualization catalogue

The `src.visualizations.create_figures` function creates a defect-category count chart, boxplots for thickness/area/perimeter measures when those columns exist, and a Spearman correlation heatmap. Charts are generated from the processed dataset and are not checked-in as empty or illustrative images. Run `python -c "import pandas as pd; from src.pipeline import build_processed; from src.visualizations import create_figures; create_figures(pd.read_csv(build_processed()))"` after acquisition.
