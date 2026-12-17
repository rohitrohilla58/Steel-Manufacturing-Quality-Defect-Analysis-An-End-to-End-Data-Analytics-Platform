"""SQLite persistence for repeatable SQL exploration."""
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine
def load_database(df,db_path="data/processed/steel_quality.db",table="steel_faults"):
    path=Path(db_path); path.parent.mkdir(parents=True,exist_ok=True)
    engine=create_engine(f"sqlite:///{path}")
    df.to_sql(table,engine,if_exists="replace",index=False)
    return engine
def query_database(engine,sql):
    return pd.read_sql_query(sql,engine)
