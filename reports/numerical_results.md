# Numerical Results — Steel Plates Faults

## 1. Dataset validation

| Metric | Result |
|---|---:|
| Observations | 1,941 |
| Total columns | 34 |
| Input features | 27 |
| Binary defect labels | 7 |
| Missing cells in retrieved CSV | 0 |
| Exact duplicate rows | 0 |
| Rows with exactly one active defect label | 1,941 |
| Rows with multiple active defect labels | 0 |
| Rows with no active defect label | 0 |

Each observation has exactly one of the seven target flags set to 1. The seven class counts therefore sum to 1,941.

## 2. Defect distribution

| Defect category | Count | Share of 1,941 observations |
|---|---:|---:|
| Other_Faults | 673 | 34.67% |
| Bumps | 402 | 20.71% |
| K_Scatch | 391 | 20.14% |
| Z_Scratch | 190 | 9.79% |
| Pastry | 158 | 8.14% |
| Stains | 72 | 3.71% |
| Dirtiness | 55 | 2.83% |
| **Total** | **1,941** | **100.00%** |

**Numerical observations:** Other_Faults is the largest class (673; 34.67%). Dirtiness is the smallest (55; 2.83%). Bumps and K_Scatch together account for 793 observations (40.86%).

## 3. Overall feature summary

| Feature | Mean | Median | Std. dev. | Minimum | Q1 | Q3 | Maximum |
|---|---:|---:|---:|---:|---:|---:|---:|
| Steel_Plate_Thickness | 78.74 | 70 | 55.09 | 40 | 40 | 80 | 300 |
| Pixels_Areas | 1,893.88 | 174 | 5,168.46 | 2 | 84 | 822 | 152,655 |
| X_Perimeter | 111.86 | 26 | 301.21 | 2 | 15 | 84 | 10,449 |
| Y_Perimeter | 82.97 | 25 | 426.48 | 1 | 13 | 83 | 18,152 |
| Length_of_Conveyer | 1,459.16 | 1,364 | 144.58 | 1,227 | 1,358 | 1,650 | 1,794 |
| Sum_of_Luminosity | 206,312.15 | 19,202 | 512,293.59 | 250 | 9,522 | 83,011 | 11,591,414 |
| Luminosity_Index | -0.1313 | -0.1330 | 0.1488 | -0.9989 | -0.1950 | -0.0666 | 0.6421 |

The large differences between mean and median for Pixels_Areas, X_Perimeter, Y_Perimeter and Sum_of_Luminosity indicate strongly right-skewed distributions. Their units are not specified in the source metadata; values are reported in the dataset's recorded scale.

## 4. Feature comparison by defect

| Defect | Count | Mean thickness | Median thickness | Mean pixel area | Median pixel area | Median X perimeter |
|---|---:|---:|---:|---:|---:|---:|
| Pastry | 158 | 92.91 | 85 | 561.62 | 209 | 20 |
| Z_Scratch | 190 | 74.58 | 70 | 506.59 | 146 | 28 |
| K_Scatch | 391 | 40.18 | 40 | 7,622.65 | 6,281 | 271 |
| Stains | 72 | 50.69 | 50 | 19.92 | 16.5 | 7 |
| Dirtiness | 55 | 84.45 | 100 | 363.49 | 145 | 28 |
| Bumps | 402 | 76.93 | 70 | 238.47 | 120.5 | 17 |
| Other_Faults | 673 | 102.60 | 70 | 584.37 | 146 | 25 |

**Numerical observations:** K_Scatch has the largest mean and median pixel area (7,622.65 and 6,281). Stains has the smallest mean pixel area (19.92). These are descriptive differences in this sample; they do not establish defect causes.

## 5. Steel-type composition

| Steel type | Observations | Share |
|---|---:|---:|
| A300 | 777 | 40.03% |
| A400 | 1,164 | 59.97% |
| **Total** | **1,941** | **100.00%** |

## 6. How to reproduce

The raw CSV is stored at `data/raw/steel_plates_faults_uci.csv`. Run the pipeline and tests using the commands in the main README. The summary CSVs in this folder are rounded display tables; the raw data is retained for exact recalculation.

## Scope and limitations

- These are defect inspection observations, not all plates produced or inspected by a factory.
- Percentages above are shares of the 1,941-record sample, **not factory defect rates**.
- The data has no timestamps, machine IDs, shifts, costs, or complete process parameters.
- No causal claim or production improvement claim is made.
- The dataset is attributed to the UCI Machine Learning Repository under CC BY 4.0. See `data/ATTRIBUTION.md`.
