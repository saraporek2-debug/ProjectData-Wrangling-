# Data Quality Report — Project 4: Nobel Prizes & Laureates

## 1. Introduction

This report presents the initial data quality assessment of the three data sources used in the Nobel Prizes and Laureates Data Wrangling Project:

1. World Bank Population Dataset
2. Nobel Prize API v2.1
3. Wikipedia: Nobel Laureates by Country

The purpose is to identify potential data quality issues before the cleaning and transformation stages.

All original raw datasets were preserved and were not modified during profiling. The assessment was performed on the raw data to document its initial structure, completeness, and consistency.

# Part A: World Bank Population Dataset

## 2. Dataset Overview

| Attribute | Value |
|---|---:|
| Dataset | World Bank Population |
| Indicator Code | SP.POP.TOTL |
| Indicator Name | Population, total |
| Number of Rows | 266 |
| Number of Columns | 71 |
| Number of Year Columns | 66 |
| Year Range | 1960–2025 |

The dataset was loaded using Pandas with `skiprows=4` to skip the metadata lines preceding the actual CSV header.

## 3. World Bank Data Quality Checks

### 3.1 Missing Values

The profiling process identified a total of **362 missing values**.

Missing values were found in:

- Year columns from 1960 to 1989: 2 missing values per column.
- Year columns from 1990 to 2025: 1 missing value per column.
- `Unnamed: 70`: 266 missing values.

The `Unnamed: 70` column is completely empty and may represent an extra column caused by the CSV file structure. This should be investigated during the cleaning stage.

### 3.2 Duplicate Records

The profiling process identified:

- Number of fully duplicated rows: 0.

This indicates that no completely identical records were detected. However, duplicate country names or country codes should be investigated separately.

### 3.3 Data Types

The dataset contains:

- String columns for country names, country codes, and indicator information.
- Float64 columns for population values across different years.

The detected data types are generally appropriate for the dataset structure.

### 3.4 Regional Aggregates

The dataset includes regional and income-group aggregates in addition to individual countries.

These records should be identified and handled carefully during the cleaning and integration stages to avoid treating regional totals as individual country populations.

## 4. Identified World Bank Data Quality Issues

| Issue | Observation | Recommended Action |
|---|---|---|
| Missing Values | 362 missing cells | Investigate missing values before deciding how to handle them |
| Empty Column | `Unnamed: 70` contains 266 missing values | Remove from the cleaned copy if confirmed unnecessary |
| Regional Aggregates | Dataset contains regional aggregate records | Distinguish aggregates from individual countries |
| Potential Duplicate Keys | No fully duplicated rows detected | Check country names and codes separately |
| Data Types | Year columns are float64 | Validate numeric values during cleaning |

## 5. World Bank Recommendations

The following actions are recommended for the next stages:

1. Investigate missing population values and determine an appropriate handling strategy.
2. Check whether the `Unnamed: 70` column is an unnecessary empty column.
3. Identify regional aggregates and distinguish them from individual countries.
4. Check for duplicate country names and country codes.
5. Preserve the original raw dataset and perform cleaning on a separate copy.
6. Validate the cleaned dataset before using it in the integration stage.

# Part B: Nobel Prize API Dataset

## 6. Dataset Overview

| Attribute | Value |
|---|---:|
| Data Source | Nobel Prize API v2.1 |
| Total Laureate Records | 1,028 |
| Individual People | 1,000 |
| Organizations | 28 |
| Unique IDs | 1,028 |
| Duplicate IDs | 0 |
| Total Prize Records | 1,036 |
| Raw JSON Files | 2 |

The Nobel API data was collected using pagination with the `limit` and `offset` parameters.

The original API responses were saved as JSON files in the raw data directory.

## 7. Nobel API Data Quality Checks

### 7.1 Missing Values

The initial profiling identified 28 records with missing person-related attributes. Further investigation showed that these records represent organizations rather than individuals.

Therefore, gender and birth information are not applicable to these organization records.

Among the 1,000 individual laureates:

- Missing gender: 0
- Missing birth date: 0
- Missing birth city: 7
- Missing birth country: 3
- Missing current birth country: 3

### 7.2 Records Requiring Further Investigation

Three people have missing birth city and country:

- ID 1004: Abdulrazak Gurnah
- ID 1046: James A. Robinson
- ID 1052: John M. Martinis

Four additional people have missing birth city:

- ID 977: M. Stanley Whittingham
- ID 1057: Maria Corina Machado
- ID 986: Michael Houghton
- ID 1060: Peter Howitt

### 7.3 Organizations and Individuals

The dataset contains both individual laureates and organizations.

Organization records do not have person-related attributes such as gender, birth date, or birth location.

These attributes should be treated as not applicable rather than as errors.

### 7.4 Duplicate Records

The profiling process identified:

- Total unique laureate IDs: 1,028
- Duplicate IDs: 0

No duplicate laureate IDs were detected.

## 8. Nobel API Data Quality Decisions

- Organization records will be preserved.
- Missing values will not be replaced with guessed information.
- No laureate records will be deleted during profiling.
- Missing birth-location values will be documented for further investigation during the cleaning stage.
- Original JSON files remain unchanged.
- Individual laureates and organizations will be handled separately when analyzing person-related attributes.

# Part C: Wikipedia Nobel Laureates by Country Dataset

## 9. Dataset Overview

| Attribute | Value |
|---|---:|
| Data Source | Wikipedia: Nobel Laureates by Country |
| File Format | HTML |
| Raw File | wikipedia_nobel_laureates_by_country.html |
| Total Extracted Tables | 11 |
| Total Rows Across Tables | 125 |
| Main Country Table | Table 5 |
| Main Table Rows | 84 |
| Main Table Columns | 2 |
| Valid Country Rows | 83 |

The Wikipedia page was saved as a local HTML snapshot and loaded using Pandas `read_html()` for profiling.

The main country table contains the following columns:

- Country
- Number of Nobel laureates (number of Nobel Prizes)

## 10. Wikipedia Data Quality Checks

### 10.1 Missing Values

The profiling process identified **26 missing cells across all 11 extracted HTML tables**.

However, the main country table contains only **2 missing cells**, both belonging to one completely empty row.

Therefore:

- Total missing cells across all tables: 26
- Missing cells in the main country table: 2
- Completely empty rows in the main country table: 1
- Non-empty country rows: 83

The remaining missing cells occur in auxiliary and navigation tables, including a navigation template. They should not all be interpreted as missing country records.

### 10.2 Duplicate Country Names

The profiling process identified:

- Total main table rows: 84
- Valid country rows: 83
- Duplicate country names: 0

No duplicate country names were detected in the main country table.

### 10.3 Data Format and Consistency

The country-count column contains values in different formats.

For example:

- United States: `426 (429)[Note 1]`
- United Kingdom: `143 (144)[Note 2]`
- Germany: `116`

These values include laureate counts, prize counts, and footnote markers.

The column should be investigated during cleaning and transformation to separate numeric values from footnote text and to preserve the distinction between laureates and prizes.

### 10.4 Historical Country Names

The table includes historical or combined country names, such as `Russia/ USSR` and `Yugoslavia`.

These names require careful handling during country mapping and integration with the Nobel API and World Bank datasets.

## 11. Identified Wikipedia Data Quality Issues

| Issue | Observation | Recommended Action |
|---|---|---|
| Missing Values | 2 missing cells in the main country table | Investigate and handle the completely empty row in the cleaned copy |
| Auxiliary Tables | 26 missing cells across all extracted tables | Focus on the main country table and exclude irrelevant navigation tables from analysis |
| Footnote Markers | Some country counts contain footnote text | Separate footnotes from numeric values during cleaning |
| Different Count Formats | Some values contain two numbers | Preserve laureate counts and prize counts as separate measures |
| Historical Country Names | Combined and historical country names exist | Document country mapping decisions during integration |
| Duplicate Country Names | 0 duplicate country names detected | Recheck after normalization and country mapping |

## 12. Wikipedia Recommendations

The following actions are recommended for the next stages:

1. Use the main country table rather than treating all extracted HTML tables as country data.
2. Investigate and remove the completely empty row from the cleaned copy if appropriate.
3. Separate footnote markers from numeric values.
4. Preserve the distinction between the number of laureates and the number of Nobel Prizes.
5. Review historical country names before integrating with the other datasets.
6. Preserve the original HTML snapshot unchanged.

# 13. Overall Conclusion

The initial profiling identified several data quality considerations across the three datasets.

For the World Bank dataset, the main issues include missing population values, an entirely empty column, and regional aggregate records.

For the Nobel API dataset, the main considerations include mixed record types (individuals and organizations) and incomplete birth-location information for a small number of individual laureates.

For the Wikipedia dataset, the main considerations include an empty row in the main country table, footnote markers, different country-count formats, and historical country names.

No fully duplicated World Bank rows, duplicate Nobel laureate IDs, or duplicate country names in the Wikipedia main table were detected.

The original raw datasets remain unchanged. All identified issues will be passed to the cleaning stage for further investigation and appropriate handling.

**Note:** This report represents the initial data quality assessment before cleaning. It does not claim that the identified issues have already been resolved.