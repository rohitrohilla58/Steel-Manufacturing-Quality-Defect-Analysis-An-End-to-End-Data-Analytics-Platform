-- The Python pipeline writes the validated dataframe to this table.
-- Column types are inferred by pandas/SQLAlchemy; source target flags remain integers.
CREATE TABLE IF NOT EXISTS steel_faults (
    -- See data/data_dictionary.md for the 27 source predictors and seven binary labels.
    defect_type TEXT
);
