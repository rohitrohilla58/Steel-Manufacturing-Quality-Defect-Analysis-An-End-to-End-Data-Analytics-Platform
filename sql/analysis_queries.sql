-- 01. Observation count (not a plant production denominator).
SELECT COUNT(*) AS observations FROM steel_faults;

-- 02. Count by derived defect category.
SELECT defect_type, COUNT(*) AS observations FROM steel_faults GROUP BY defect_type ORDER BY observations DESC;

-- 03. Percentage share within this defect-observation dataset.
SELECT defect_type, COUNT(*) AS n, ROUND(100.0*COUNT(*)/(SELECT COUNT(*) FROM steel_faults),2) AS pct
FROM steel_faults GROUP BY defect_type ORDER BY n DESC;

-- 04. Mean and median are handled in Python; this query provides mean thickness by category.
SELECT defect_type, AVG(Steel_Plate_Thickness) AS mean_thickness
FROM steel_faults GROUP BY defect_type ORDER BY mean_thickness DESC;

-- 05. Area range by defect category.
SELECT defect_type, MIN(Pixels_Areas) AS min_area, AVG(Pixels_Areas) AS mean_area, MAX(Pixels_Areas) AS max_area
FROM steel_faults GROUP BY defect_type;

-- 06. Perimeter summary by category.
SELECT defect_type, AVG(X_Perimeter) AS mean_x_perimeter, AVG(Y_Perimeter) AS mean_y_perimeter
FROM steel_faults GROUP BY defect_type;

-- 07. Steel-type indicators by category.
SELECT defect_type, SUM(TypeOfSteel_A300) AS a300_records, SUM(TypeOfSteel_A400) AS a400_records
FROM steel_faults GROUP BY defect_type;

-- 08. Categories with at least 100 observations.
SELECT defect_type, COUNT(*) AS n FROM steel_faults GROUP BY defect_type HAVING COUNT(*) >= 100;

-- 09. Thickest observed plates.
SELECT * FROM steel_faults ORDER BY Steel_Plate_Thickness DESC LIMIT 10;

-- 10. Top area observations.
SELECT defect_type, Pixels_Areas FROM steel_faults ORDER BY Pixels_Areas DESC LIMIT 20;

-- 11. Conveyor length range.
SELECT MIN(Length_of_Conveyer) AS min_conveyor, AVG(Length_of_Conveyer) AS avg_conveyor, MAX(Length_of_Conveyer) AS max_conveyor
FROM steel_faults;

-- 12. CASE expression to classify source thickness values by within-sample median.
SELECT CASE WHEN Steel_Plate_Thickness >= (SELECT AVG(Steel_Plate_Thickness) FROM steel_faults)
            THEN 'At/above mean' ELSE 'Below mean' END AS thickness_band, COUNT(*) AS n
FROM steel_faults GROUP BY thickness_band;

-- 13. Subquery: categories whose average defect area exceeds the overall average.
SELECT defect_type, AVG(Pixels_Areas) AS category_mean_area
FROM steel_faults GROUP BY defect_type
HAVING AVG(Pixels_Areas) > (SELECT AVG(Pixels_Areas) FROM steel_faults);

-- 14. Count each one-hot fault flag; compare with derived category counts.
SELECT SUM(Pastry) AS pastry, SUM(Z_Scratch) AS z_scratch, SUM(K_Scatch) AS k_scatch,
       SUM(Stains) AS stains, SUM(Dirtiness) AS dirtiness, SUM(Bumps) AS bumps,
       SUM(Other_Faults) AS other_faults FROM steel_faults;

-- 15. Duplicate measurement profiles (all listed values equal).
SELECT X_Minimum, X_Maximum, Y_Minimum, Y_Maximum, Pixels_Areas, COUNT(*) AS repeats
FROM steel_faults GROUP BY X_Minimum, X_Maximum, Y_Minimum, Y_Maximum, Pixels_Areas
HAVING COUNT(*) > 1 ORDER BY repeats DESC;

-- 16. Category-wise average luminosity.
SELECT defect_type, AVG(Sum_of_Luminosity) AS mean_luminosity,
       AVG(Minimum_of_Luminosity) AS mean_min_luminosity,
       AVG(Maximum_of_Luminosity) AS mean_max_luminosity
FROM steel_faults GROUP BY defect_type;

-- 17. Join example: category totals joined to category area averages.
WITH counts AS (SELECT defect_type, COUNT(*) AS n FROM steel_faults GROUP BY defect_type),
     areas AS (SELECT defect_type, AVG(Pixels_Areas) AS mean_area FROM steel_faults GROUP BY defect_type)
SELECT counts.defect_type, counts.n, areas.mean_area
FROM counts JOIN areas ON counts.defect_type = areas.defect_type ORDER BY counts.n DESC;
