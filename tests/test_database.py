import pandas as pd
from src.database import load_database,query_database

def test_sqlite_roundtrip(tmp_path):
    frame=pd.DataFrame({"defect_type":["A","B"],"Pixels_Areas":[10,20]})
    engine=load_database(frame,tmp_path/"test.db")
    result=query_database(engine,"SELECT defect_type, COUNT(*) AS n FROM steel_faults GROUP BY defect_type")
    assert result["n"].sum()==2
