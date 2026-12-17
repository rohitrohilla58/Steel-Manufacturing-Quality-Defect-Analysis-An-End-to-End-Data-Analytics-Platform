"""Download and persist the UCI Steel Plates Faults dataset."""
from __future__ import annotations
import json
from pathlib import Path
import pandas as pd

UCI_ID = 198
SOURCE_URL = "https://archive.ics.uci.edu/dataset/198/steel+plates+faults"
DOI = "https://doi.org/10.24432/C5J88N"

def fetch_dataset():
    try:
        from ucimlrepo import fetch_ucirepo
    except ImportError as exc:
        raise RuntimeError("Install requirements.txt; ucimlrepo is required for acquisition.") from exc
    dataset = fetch_ucirepo(id=UCI_ID)
    features = dataset.data.features.copy()
    targets = dataset.data.targets.copy()
    if len(features) != len(targets):
        raise ValueError("UCI features and targets have different row counts.")
    frame = pd.concat([features, targets], axis=1)
    if frame.empty or frame.shape[1] != 34:
        raise ValueError(f"Unexpected UCI schema: {frame.shape}; expected 27 features + 7 targets.")
    return frame, dataset

def acquire(output_dir: str | Path = "data/raw") -> Path:
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    frame, dataset = fetch_dataset()
    csv_path = out / "steel_plates_faults_uci.csv"
    frame.to_csv(csv_path, index=False)
    metadata = {
        "dataset": "Steel Plates Faults",
        "uci_id": UCI_ID,
        "source_url": SOURCE_URL,
        "doi": DOI,
        "license": "CC BY 4.0",
        "retrieved_utc": pd.Timestamp.now(tz="UTC").isoformat(),
        "rows": int(frame.shape[0]),
        "columns": int(frame.shape[1]),
        "feature_columns": list(dataset.data.features.columns),
        "target_columns": list(dataset.data.targets.columns),
        "note": "UCI tabular defect inspection/classification data; not factory time-series production logs."
    }
    (out / "source_metadata.json").write_text(json.dumps(metadata, indent=2), encoding="utf-8")
    return csv_path

if __name__ == "__main__":
    print(f"Saved: {acquire()}")
