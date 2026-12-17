# SQL analysis

Load data with `python -m src.pipeline` and create the database using `python -c "import pandas as pd; from src.pipeline import build_processed; from src.database import load_database; load_database(pd.read_csv(build_processed()))"`. Execute `analysis_queries.sql` against the resulting `steel_faults` table. The queries cover counts, grouping, filters, aggregates, CASE, subqueries, and a CTE join.
