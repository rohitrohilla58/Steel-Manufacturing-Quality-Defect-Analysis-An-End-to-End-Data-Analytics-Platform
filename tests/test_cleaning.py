import pandas as pd
import pytest
from src.cleaning import TARGETS,prepare_frame,validate_frame,iqr_outlier_flags

def fixture_frame():
    rows=[]
    for i,label in enumerate(TARGETS[:2]):
        row={"Pixels_Areas":10+i,"Steel_Plate_Thickness":2+i}
        row.update({t:int(t==label) for t in TARGETS})
        rows.append(row)
    return pd.DataFrame(rows)

def test_prepare_preserves_rows_and_derives_labels():
    df=fixture_frame(); result=prepare_frame(df)
    assert len(result)==len(df)
    assert result["defect_type"].tolist()==TARGETS[:2]

def test_multiple_target_is_explicit():
    df=fixture_frame(); df.loc[0,TARGETS[1]]=1
    assert prepare_frame(df).loc[0,"defect_type"]=="Multiple"

def test_missing_target_rejected():
    with pytest.raises(ValueError): validate_frame(pd.DataFrame({"Pixels_Areas":[1]}))

def test_iqr_flags_return_boolean_columns():
    flags=iqr_outlier_flags(pd.DataFrame({"x":[1,2,3,100]}))
    assert flags["x_outlier"].dtype==bool
