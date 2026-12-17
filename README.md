# Steel Manufacturing Quality & Defect Analysis

An end-to-end analytics platform for exploring steel-plate surface-defect inspection data from the UCI Machine Learning Repository.

> **Data scope:** The source contains 1,941 steel-plate defect observations, 27 numeric/geometric/optical predictors and seven binary defect labels. It is an inspection/classification dataset, not a time-stamped factory production history; results must not be interpreted as plant-wide defect rates or causal process effects.

The project will provide reproducible acquisition, cleaning, exploratory and statistical analysis, SQL querying, a Streamlit dashboard, automated tests and a documented report.

## Current status
Project implementation is in progress. Run the acquisition script to retrieve the CC BY 4.0 dataset from UCI; raw data is intentionally not fabricated or committed.

## Quick start
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python -m src.data_loader
streamlit run app.py
```

See the final documentation for methodology, attribution, limitations and validated findings.
