# Nobel API Data Profiling Report

## 1. Dataset Overview

- Data Source: Nobel Prize API v2.1
- Source files: 2 JSON files
- Total laureate records: 1,028
- Individual people: 1,000
- Organizations: 28
- Unique IDs: 1,028
- Duplicate IDs: 0
- Total prize records: 1,036

The dataset contains both individual laureates and organizations. Person-related attributes such as gender and birth information are not applicable to organization records.

## 2. Raw Missing Values Across All Records

The initial profiling examined all 1,028 records, including individuals and organizations.

| Attribute | Missing Values |
|---|---:|
| id | 0 |
| knownName | 28 |
| givenName | 28 |
| familyName | 30 |
| fullName | 28 |
| gender | 28 |
| birth | 28 |
| nobelPrizes | 0 |

These counts include organization records, for which some person-related fields are not applicable.

## 3. Missing Values Among Individual Laureates

After separating the 1,000 individual people from the 28 organizations, the following results were identified:

| Attribute | Missing Values |
|---|---:|
| Gender | 0 |
| Birth date | 0 |
| Birth city | 7 |
| Birth country | 3 |
| Current birth country | 3 |

The missing birth-location values should be investigated during the cleaning stage. No missing information should be replaced with guessed values.

## 4. Records Requiring Further Investigation

Three individuals have missing birth city, birth country, and current birth country:

- ID 1004: Abdulrazak Gurnah
- ID 1046: James A. Robinson
- ID 1052: John M. Martinis

Four additional individuals have missing birth city:

- ID 977: M. Stanley Whittingham
- ID 1057: Maria Corina Machado
- ID 986: Michael Houghton
- ID 1060: Peter Howitt

## 5. Gender Distribution Among Individual Laureates

| Gender | Count |
|---|---:|
| Male | 931 |
| Female | 69 |
| Missing | 0 |
| Total | 1,000 |

Organization records are excluded from this gender distribution because gender is not applicable to organizations.

## 6. Prize Category Distribution

| Prize Category | Count |
|---|---:|
| Economic Sciences | 101 |
| Physics | 231 |
| Chemistry | 202 |
| Literature | 123 |
| Peace | 144 |
| Physiology or Medicine | 235 |
| Total | 1,036 |

One laureate may have multiple Nobel Prize records, so the number of prize records is greater than the number of laureate records.

## 7. Data Quality Notes and Decisions

- The dataset contains 1,000 individual people and 28 organizations.
- Organization records are preserved.
- Missing person-related attributes in organization records are treated as not applicable, not as errors.
- Seven individuals have missing birth city information.
- Three individuals have missing birth country and current birth country information.
- No duplicate laureate IDs were detected.
- Original raw JSON files were preserved without modification.
- Missing birth-location information will be investigated during cleaning.
- No records were deleted or modified during profiling.

## 8. Conclusion

The Nobel API dataset contains 1,028 laureate records and 1,036 prize records.

Separating individuals from organizations provides a more accurate assessment of missing personal information. Among the 1,000 individual laureates, gender and birth date are complete, while a small number of birth-location fields require further investigation.

The raw JSON files remain unchanged, and all identified data quality issues are documented for the cleaning stage.