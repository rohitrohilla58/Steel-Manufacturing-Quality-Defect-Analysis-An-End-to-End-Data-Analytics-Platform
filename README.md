# Steel Manufacturing Quality & Defect Analysis

An end-to-end analytics platform for steel-plate surface-defect inspection observations using Python, statistics, SQL and Streamlit.

> **Scope:** UCI provides 1,941 defect observations, 27 predictors and seven binary target columns. This is not a complete factory production log, does not provide a denominator of all inspected plates, and is not a time series. Category percentages are shares of records in this dataset—not plant defect rates. Associations do not establish causality.

## Dataset and attribution
- [UCI Steel Plates Faults](https://archive.ics.uci.edu/dataset/198/steel+plates+faults), DOI [10.24432/C5J88N](https://doi.org/10.24432/C5J88N)
- Buscema, M., Terzi, S., & Tastle, W. (2010). *Steel Plates Faults* [Dataset]. UCI Machine Learning Repository.
- License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- Raw CSV: [data/raw/steel_plates_faults_uci.csv](data/raw/steel_plates_faults_uci.csv). The committed copy was retrieved from a public GitHub mirror of the UCI dataset; see [data/ATTRIBUTION.md](data/ATTRIBUTION.md) for source and credit.

The 27 predictors describe defect coordinates, pixel area, perimeter, luminosity, conveyor length, steel type, thickness and geometric indices. Seven binary targets represent Pastry, Z_Scratch, K_Scatch, Stains, Dirtiness, Bumps and Other_Faults. See [data/data_dictionary.md](data/data_dictionary.md).

## Actual numerical results

The following figures were calculated from the committed 1,941-row CSV—not typed as illustrative examples.

### Dataset validation

| Metric | Measured value |
|---|---:|
| Observations | **1,941** |
| Columns | **34** |
| Predictor features | **27** |
| Defect target columns | **7** |
| Missing cells | **0** |
| Exact duplicate rows | **0** |
| Rows with exactly one active defect label | **1,941** |

### Defect distribution

| Defect category | Count | Share of dataset |
|---|---:|---:|
| Other_Faults | **673** | **34.67%** |
| Bumps | **402** | **20.71%** |
| K_Scatch | **391** | **20.14%** |
| Z_Scratch | **190** | **9.79%** |
| Pastry | **158** | **8.14%** |
| Stains | **72** | **3.71%** |
| Dirtiness | **55** | **2.83%** |
| **Total** | **1,941** | **100.00%** |

### Selected feature statistics

| Feature | Mean | Median | Std. deviation | Minimum | Maximum |
|---|---:|---:|---:|---:|---:|
| Steel_Plate_Thickness | 78.74 | 70 | 55.09 | 40 | 300 |
| Pixels_Areas | 1,893.88 | 174 | 5,168.46 | 2 | 152,655 |
| X_Perimeter | 111.86 | 26 | 301.21 | 2 | 10,449 |
| Y_Perimeter | 82.97 | 25 | 426.48 | 1 | 18,152 |
| Length_of_Conveyer | 1,459.16 | 1,364 | 144.58 | 1,227 | 1,794 |

### Selected comparison by defect

| Defect | Count | Mean plate thickness | Median pixel area |
|---|---:|---:|---:|
| Pastry | 158 | 92.91 | 209 |
| Z_Scratch | 190 | 74.58 | 146 |
| K_Scatch | 391 | 40.18 | 6,281 |
| Stains | 72 | 50.69 | 16.5 |
| Dirtiness | 55 | 84.45 | 145 |
| Bumps | 402 | 76.93 | 120.5 |
| Other_Faults | 673 | 102.60 | 146 |

**What the numbers say:** Other_Faults is the largest category (673 records; 34.67%). K_Scatch has the largest median pixel area (6,281), while Stains has the smallest median pixel area (16.5). These are descriptive patterns in this sample, not proof of root causes.

Full report: [reports/numerical_results.md](reports/numerical_results.md). Downloadable tables: [defect_distribution.csv](reports/defect_distribution.csv), [feature_summary.csv](reports/feature_summary.csv), and [defect_feature_comparison.csv](reports/defect_feature_comparison.csv).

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
- `data/raw/`: committed source CSV used for the numerical snapshot.
- `src/data_loader.py`: official dataset retrieval and provenance.
- `src/cleaning.py`, `src/pipeline.py`: validation and processed CSV generation.
- `src/analysis.py`, `src/statistics.py`: descriptive and inferential analysis.
- `src/database.py`, `sql/`: SQLite persistence and 17 analytical queries.
- `src/visualizations.py`: reproducible Matplotlib/Seaborn figures.
- `notebooks/`: four notebooks for understanding, cleaning, EDA and statistics.
- `app.py`: five-view Streamlit dashboard.
- `tests/`: data-processing and database tests.
- `reports/`: numerical results, methods and generated findings.

## Installation and execution
Python 3.10+ recommended.

```bash
git clone https://github.com/rohitrohilla58/Steel-Manufacturing-Quality-Defect-Analysis-An-End-to-End-Data-Analytics-Platform.git
cd Steel-Manufacturing-Quality-Defect-Analysis-An-End-to-End-Data-Analytics-Platform
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m src.pipeline
streamlit run app.py
pytest -q
python scripts/generate_report.py
```

The committed CSV means the analysis can start without downloading the dataset again. The official UCI acquisition script remains available to retrieve a fresh copy when internet access is available.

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
- The committed numerical tables are descriptive; they do not establish causes or factory-wide defect rates.

## Resume-ready description
**Steel Manufacturing Quality & Defect Analysis | Python, Pandas, SQL, SQLite, SciPy, Streamlit**
- Analyzed **1,941** UCI steel-plate defect observations across **27** inspection features and **7** defect labels.
- Quantified defect distribution, including **673 Other_Faults (34.67%)**, **402 Bumps (20.71%)** and **391 K_Scatch (20.14%)**.
- Compared plate thickness, pixel area and perimeter by defect category; implemented non-parametric hypothesis tests and 17 SQL queries.
- Developed a Streamlit dashboard with interactive filters, statistical insights and record-level exploration.

Use measured findings only within the dataset's stated scope. Do not describe sample shares as factory defect rates or claim defect reduction/prediction.

## Acknowledgements
Thanks to M. Buscema, S. Terzi and W. Tastle and UCI for publishing the dataset under CC BY 4.0.
