# Steel Manufacturing Quality & Defect Analysis

An end-to-end analytics platform for steel-plate surface-defect inspection observations using Python, statistics, SQL and Streamlit.

> **Scope:** UCI provides 1,941 defect observations, 27 predictors and seven binary target columns. This is not a complete factory production log, does not provide a denominator of all inspected plates, and is not a time series. Category percentages are shares of records in this dataset—not plant defect rates. Associations do not establish causality.

## Dataset and attribution
- [UCI Steel Plates Faults](https://archive.ics.uci.edu/dataset/198/steel+plates+faults), DOI [10.24432/C5J88N](https://doi.org/10.24432/C5J88N)
- Buscema, M., Terzi, S., & Tastle, W. (2010). *Steel Plates Faults* [Dataset]. UCI Machine Learning Repository.
- License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

The 27 predictors describe defect coordinates, pixel area, perimeter, luminosity, conveyor length, steel type, thickness and geometric indices. Seven binary targets represent Pastry, Z_Scratch, K_Scatch, Stains, Dirtiness, Bumps and Other_Faults. See [data/data_dictionary.md](data/data_dictionary.md). Raw data is acquired at runtime through the official UCI client; no fabricated data is committed.

## Technology
Python, Pandas, NumPy, SciPy, Matplotlib, Seaborn, Plotly, SQLAlchemy, SQLite, Streamlit, Jupyter and pytest.

## Architecture
```text
UCI dataset -> src/data_loader.py -> data/raw/
            -> src/cleaning.py + src/pipeline.py -> data/processed/
            -> notebooks / SQLite + SQL / Streamlit app.py
            -> statistical analysis / figures / generated findings
```

## Repository structure
- `src/data_loader.py`: official dataset retrieval and provenance.
- `src/cleaning.py`, `src/pipeline.py`: validation and processed CSV generation.
- `src/analysis.py`, `src/statistics.py`: descriptive and inferential analysis.
- `src/database.py`, `sql/`: SQLite persistence and 17 analytical queries.
- `src/visualizations.py`: reproducible Matplotlib/Seaborn figures.
- `notebooks/`: four notebooks for understanding, cleaning, EDA and statistics.
- `app.py`: five-view Streamlit dashboard.
- `tests/`: data-processing and database tests.
- `reports/`: scope, methods and generated findings.

## Installation and execution
Python 3.10+ recommended.

```bash
git clone https://github.com/rohitrohilla58/Steel-Manufacturing-Quality-Defect-Analysis-An-End-to-End-Data-Analytics-Platform.git
cd Steel-Manufacturing-Quality-Defect-Analysis-An-End-to-End-Data-Analytics-Platform
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m src.data_loader
python -m src.pipeline
streamlit run app.py
pytest -q
python scripts/generate_report.py
python -c "import pandas as pd; from src.pipeline import build_processed; from src.visualizations import create_figures; create_figures(pd.read_csv(build_processed()))"
```

Acquisition requires internet access to UCI. If the source service is unavailable, retry; do not substitute fabricated rows.

## Methodology
1. Inspect dimensions, types, summaries, missingness and duplicates.
2. Preserve original rows; validate binary targets; flag rather than automatically delete outliers and duplicates. Derive `defect_type` only for exactly one active target; zero/multiple targets are explicit.
3. Explore category counts/shares, thickness, area, perimeter, steel type, Spearman correlations and IQR outliers.
4. Apply Kruskal–Wallis with epsilon-squared, pairwise Mann–Whitney with Holm correction, chi-square with Cramér's V, and Spearman correlation.
5. Use 17 SQL queries for filtering, grouping, aggregation, CASE, subqueries and CTE joins.
6. Explore the data in dashboard views: executive overview, defect analysis, feature analysis, statistical insights and data explorer.

## Recommendations framework
Use measured category distributions to prioritize inspection review; compare measurement distributions to identify distinct signatures; treat correlations as leads for engineering investigation; and validate interventions against complete plant production/process data before claiming a defect reduction. No causal mechanism, savings or improvement is claimed from this dataset alone.

## Limitations
- Defect observations only; no all-plate denominator.
- No timestamps, machine IDs, shifts, process parameters or cost data.
- Many image-derived features have no physical units specified in the source.
- Statistical tests depend on sampling and independence assumptions.

## Resume-ready description
**Steel Manufacturing Quality & Defect Analysis | Python, Pandas, SQL, SQLite, SciPy, Streamlit**
- Built a reproducible pipeline for UCI Steel Plates Faults, validating 27 inspection features and seven binary defect labels across 1,941 observations.
- Explored defect distributions, plate thickness, pixel area, perimeter and feature relationships using Pandas and visualization libraries.
- Implemented non-parametric hypothesis tests, effect-size reporting and 17 SQL queries.
- Developed a Streamlit dashboard with interactive filters, statistical insights and record-level exploration.

Use this description after running the pipeline and tests locally. Add measured findings only after retrieving the official dataset.

## Acknowledgements
Thanks to M. Buscema, S. Terzi and W. Tastle and UCI for publishing the dataset under CC BY 4.0.
