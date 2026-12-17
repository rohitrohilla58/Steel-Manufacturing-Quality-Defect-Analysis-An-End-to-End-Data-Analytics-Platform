"""End-to-end preparation command."""
from pathlib import Path
import pandas as pd
from .data_loader import acquire
from .cleaning import prepare_frame, validate_frame

DEFAULT_RAW = Path("data/raw/steel_plates_faults_uci.csv")

def build_processed(raw_path=None, output_path="data/processed/steel_plates_faults_clean.csv"):
    # Prefer the version-controlled dataset so the project runs without a new download.
    # Fall back to the official UCI acquisition script only if the local CSV is absent.
    if raw_path is not None:
        raw = Path(raw_path)
    elif DEFAULT_RAW.exists():
        raw = DEFAULT_RAW
    else:
        raw = acquire()
    frame = pd.read_csv(raw)
    validate_frame(frame)
    processed = prepare_frame(frame)
    dest = Path(output_path)
    dest.parent.mkdir(parents=True, exist_ok=True)
    processed.to_csv(dest, index=False)
    return dest

if __name__ == "__main__":
    print(build_processed())
