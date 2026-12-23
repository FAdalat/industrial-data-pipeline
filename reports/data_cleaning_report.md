# Data Cleaning Report

## 1. Dataset Overview

The dataset contains industrial machine sensor measurements and machine
failure information. It consists of **10,000 observations and 14
columns**, including machine type, air temperature, process temperature,
rotational speed, torque, tool wear, and machine failure indicators.

The dataset was inspected using Python and Pandas to evaluate its
structure, completeness, consistency, and potential anomalies.

## 2. Missing Values Analysis

The dataset was checked for missing values across all columns.

The analysis identified **zero missing values**. All 14 columns are
complete, and no missing-value treatment was required.

## 3. Duplicate Records Analysis

Duplicate records were investigated using the `UDI` identifier,
`Product ID`, and complete-row comparisons.

The results showed:

-   Duplicate `UDI` values: 0
-   Duplicate `Product ID` values: 0
-   Duplicate rows: 0

Therefore, no duplicate records were identified.

## 4. Data Validation

The dataset was checked for invalid data types and values outside the
expected ranges.

The validation included:

-   Checking machine type values.
-   Checking for negative sensor measurements.
-   Checking that machine failure and failure-mode indicators contain
    valid binary values (`0` or `1`).

No invalid values were identified during these checks.

## 5. Outlier Detection

The Interquartile Range (IQR) method was used to identify statistical
outliers in numerical sensor measurements.

The method calculates the first quartile (Q1), third quartile (Q3), and
interquartile range:

**IQR = Q3 − Q1**

Values below **Q1 − 1.5 × IQR** or above **Q3 + 1.5 × IQR** were
classified as outliers.

The following results were obtained:

  Sensor measurement      Number of outliers
  --------------------- --------------------
  Air temperature                          0
  Process temperature                      0
  Rotational speed                       418
  Torque                                  69
  Tool wear                                0

## 6. Outlier Investigation

The identified outliers in rotational speed and torque were investigated
to understand their relationship with machine failures.

### 6.1 Rotational Speed

-   Minimum recorded value: 1,168 rpm
-   Maximum recorded value: 2,886 rpm
-   Outlier records: 418
-   Records without machine failure: 383
-   Records with machine failure: 35
-   Failure rate among outliers: **8.37%**

### 6.2 Torque

-   Minimum recorded value: 3.8 Nm
-   Maximum recorded value: 76.6 Nm
-   Outlier records: 69
-   Records without machine failure: 7
-   Records with machine failure: 62
-   Failure rate among outliers: **89.86%**

### 6.3 Combined Outlier Analysis

The two outlier groups were also examined together.

-   Unique records identified as outliers: 459
-   Records appearing in both outlier groups: 28
-   Machine failures among combined outlier records: 72
-   Failure rate among combined outlier records: **15.69%**

For comparison, the overall machine failure rate in the dataset was
**3.39%**.

These results indicate an association between unusual sensor
measurements and machine failures, particularly for torque. However,
this analysis does not establish a causal relationship.

## 7. Data Cleaning Decisions

No records were removed during the cleaning process.

Although statistical outliers were identified, the investigation showed
that some of these records contain valuable information about machine
failures. Removing them could result in the loss of important
observations for future predictive-maintenance analysis.

All 10,000 observations were therefore retained for subsequent
processing and analysis.

## 8. Conclusion

The dataset was successfully inspected and validated. No missing values,
duplicate records, or invalid values were identified.

The IQR method detected 418 rotational-speed outliers and 69 torque
outliers, representing 459 unique observations after accounting for
overlapping records.

The investigation revealed a higher machine failure rate among outlier
observations compared with the overall dataset. Consequently, all
records were preserved to maintain potentially useful information for
future analysis.

The dataset is ready for the next stages of the industrial data analysis
pipeline.
