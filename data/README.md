# Dataset files

- `raw/steel_plates_faults_uci.csv`: committed 1,941-row, 34-column CSV used to calculate the repository's numerical results.
- `data_dictionary.md`: definitions of the 27 predictors and seven target labels.
- `ATTRIBUTION.md`: original UCI citation, licence and the public mirror used to retrieve the CSV.

Original dataset: [UCI Steel Plates Faults, ID 198](https://archive.ics.uci.edu/dataset/198/steel+plates+faults), DOI https://doi.org/10.24432/C5J88N. License: CC BY 4.0.

The committed CSV was retrieved from this public GitHub mirror: https://github.com/iamMPAI/Steel-plates-faults/blob/main/stell-faults.csv. It contains the 27 feature columns and seven one-hot target columns. The numerical report is calculated from this CSV. The official `src.data_loader` acquisition route is also retained so the source can be fetched directly from UCI when network access is available.
