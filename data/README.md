# Dataset acquisition

Run `python -m src.data_loader` from the repository root. The script retrieves UCI dataset **198** via the official `ucimlrepo` client and writes the unmodified feature/target table to `data/raw/steel_plates_faults_uci.csv`, plus retrieval metadata.

- Official page: https://archive.ics.uci.edu/dataset/198/steel+plates+faults
- DOI: https://doi.org/10.24432/C5J88N
- License: CC BY 4.0; retain attribution.
- Published dataset: 1,941 rows, 27 predictors and seven binary target columns.

The execution environment used to initialize this repository did not have outbound network access, so no raw data file is claimed to have been downloaded or committed. Acquisition is reproducible on a network-enabled machine.
