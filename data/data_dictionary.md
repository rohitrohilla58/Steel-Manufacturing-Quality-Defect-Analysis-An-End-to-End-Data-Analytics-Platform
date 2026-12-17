# Data dictionary

The UCI Steel Plates Faults dataset contains 1,941 inspection observations. The 27 predictors describe plate-defect geometry, optical/luminosity characteristics, conveyor length, steel type and thickness. Seven binary target columns encode fault categories.

| Field | Meaning |
|---|---|
| X_Minimum, X_Maximum | Defect extent along X coordinate |
| Y_Minimum, Y_Maximum | Defect extent along Y coordinate |
| Pixels_Areas | Area measured in image pixels |
| X_Perimeter, Y_Perimeter | Perimeter-related image measurements |
| Sum_of_Luminosity | Sum of pixel luminosity |
| Minimum_of_Luminosity, Maximum_of_Luminosity | Pixel luminosity bounds |
| Length_of_Conveyer | Conveyor length feature |
| TypeOfSteel_A300, TypeOfSteel_A400 | Binary steel-type indicators |
| Steel_Plate_Thickness | Plate thickness (source does not specify a unit in the variable table) |
| Edges_Index, Empty_Index, Square_Index | Shape/edge descriptors |
| Outside_X_Index, Edges_X_Index, Edges_Y_Index | Shape/edge descriptors |
| Outside_Global_Index | Global outside-edge descriptor |
| LogOfAreas, Log_X_Index, Log_Y_Index | Log-transformed geometric descriptors |
| Orientation_Index | Orientation descriptor |
| Luminosity_Index | Luminosity descriptor |
| SigmoidOfAreas | Sigmoid-transformed area descriptor |

## Target columns
`Pastry`, `Z_Scratch`, `K_Scatch`, `Stains`, `Dirtiness`, `Bumps`, `Other_Faults` are binary indicators. The pipeline preserves all seven columns and derives a convenience `defect_type` label only for rows with exactly one active target. Rows with zero or multiple active targets are explicitly marked `Unlabelled` or `Multiple`, never silently coerced.

**Interpretation caution:** pixel-based measures and indices are not physical units unless the source explicitly defines them. Do not describe these records as total plant production or infer a defect rate among all plates; the dataset is a set of fault observations.
