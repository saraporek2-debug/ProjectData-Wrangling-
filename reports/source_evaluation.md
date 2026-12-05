# Source Evaluation - Project 4 (Nobel Prizes & Laureates)

This section evaluates the three data sources based on reliability, readability, cleanliness, and longevity.

## 1. Source Comparison

| Criteria | 1. Nobel Prize API v2.1 | 2. Wikipedia: Laureates by Country | 3. World Bank Population |
|---|---|---|---|
| Format | Nested JSON, paged using offset and limit | HTML table | ZIP containing CSV files |
| Publisher | Nobel Prize Outreach | Volunteer editors | World Bank |
| Reliability | High - official primary source for Nobel laureates and prizes | Medium - community-edited and may contain errors | High - official population statistics |
| Readability | Good - structured JSON, but nested fields require parsing | Fair - requires HTML parsing and table extraction | Good - CSV format with 4 metadata lines |
| Cleanliness | Organizations mixed with individuals; historical and current country names; incomplete birth-location information | Footnote markers, multiple country counts, historical country names, and one completely empty row in the main table | Regional aggregates, missing values, metadata lines, and an extra empty column |
| Longevity | Good - versioned API, although future versions may change | Fair - page layout may change; cached copy should be preserved | Good - stable indicator code SP.POP.TOTL, with possible historical revisions |
| Rows retrieved | 1,028 laureates (1,036 prize records) | 84 rows in the main country table (83 non-empty country rows) | 266 rows |
| Columns retrieved | Nested JSON objects; not a fixed tabular structure | 2 columns in the main country table | 71 total columns, including 66 year columns (1960–2025) |
| Raw files retrieved | 2 JSON files | 1 HTML snapshot | 3 CSV files |
| Recorded at (UTC) | 2026-12-05T01:10:41.748288+00:00 | 2026-12-05T01:41:11.624873+00:00 | 2026-12-05T01:10:41.748288+00:00 |
| Licence / Terms | Verify Nobel Prize API terms before final submission | Verify applicable page licence and attribution requirements | CC BY 4.0 - verify dataset attribution |

**Wikipedia profiling note:** The saved HTML page contains 11 extracted tables and 125 rows in total. The main country table is Table 5, containing 84 rows and 2 columns. It has 83 non-empty country rows and one completely empty row. No duplicate country names were found in the main table. The 26 missing cells across all extracted tables include navigation and auxiliary tables, so they should not all be interpreted as missing country data.

## 2. Why Each Source Was Chosen

- **Nobel Prize API:** The authoritative source for laureates, prize categories, award years, motivations, and prize shares (portion).
- **Wikipedia:** Provides an independent country-based reference for comparing laureate counts and explaining differences.
- **World Bank:** Provides population data by country and year, which is required to calculate laureates per 10 million people.

## 3. Main Risks and How the Pipeline Handles Them

1. **Wikipedia layout changes:** Download the page once, preserve a raw HTML snapshot, and use the cached copy for subsequent runs.
2. **World Bank data revisions:** Preserve the original downloaded files and record their SHA-256 hashes in MANIFEST.csv.
3. **Nobel API version changes:** Save the raw JSON responses so the pipeline can be rerun offline.
4. **Historical country names:** Preserve original country names and document any mapping decisions during integration.
5. **Missing and inconsistent data:** Profile the raw datasets before cleaning and document all cleaning decisions.
6. **Mixed record types in Nobel data:** Distinguish individual laureates from organizations during profiling and avoid treating organization-specific missing birth attributes as errors.
7. **Wikipedia footnotes and count formats:** Preserve the original HTML snapshot and handle footnote markers and the different laureate/prize counts during cleaning and transformation.

## 4. World Bank Manifest Information

- Main file: API_SP.POP.TOTL_DS2_en_csv_v2_257210.csv
- Rows: 266
- Total columns: 71
- Year columns: 66 (1960–2025)
- Indicator code: SP.POP.TOTL
- Manifest recorded at (UTC): 2026-12-05T01:10:41.748288+00:00
- World Bank raw files recorded in MANIFEST.csv: 3
- Total raw files currently recorded in MANIFEST.csv: 6 (2 Nobel JSON files, 3 World Bank CSV files, and 1 Wikipedia HTML file)

### SHA-256 Checksums

| File | SHA-256 |
|---|---|
| API_SP.POP.TOTL_DS2_en_csv_v2_257210.csv | 6a3173ab4dec5889c67e0f40911323db43e6f1a6cb72d15945f1800e7d137941 |
| Metadata_Country_API_SP.POP.TOTL_DS2_en_csv_v2_257210.csv | eb2b248a5a2dd23d0238b210475ca8a3753d0ae7b1207828c7db377c592880a1 |
| Metadata_Indicator_API_SP.POP.TOTL_DS2_en_csv_v2_257210.csv | f68a7b682fb54623c41e4f73185028285d3e53698f4eb7f595b8214d9cd13147 |

## 5. Nobel API Manifest and Profiling Information

- API version: 2.1
- Total laureate records: 1,028
- Individual people: 1,000
- Organizations: 28
- Unique IDs: 1,028
- Duplicate IDs: 0
- Total prize records: 1,036
- Raw JSON files: 2
- Page 1: 1,000 laureates
- Page 2: 28 laureates
- Manifest recorded at (UTC): 2026-12-05T01:10:41.748288+00:00

### Nobel API SHA-256 Checksums

| File | SHA-256 |
|---|---|
| laureates_page_1.json | 76649ef3171e269feb9e8274dbb38c8b7dc2acdbd8a01a0ecab3c1b606d524d5 |
| laureates_page_2.json | d2ca79d15f8a969a9439ed325b5248effd3e6ff5194c14e0c043e13154ff65e7 |

### Missing Values Among Individual Laureates

- Missing gender: 0
- Missing birth date: 0
- Missing birth city: 7
- Missing birth country: 3
- Missing current birth country: 3

The 28 organization records do not have person-related attributes such as gender and birth information. These values are not applicable to organizations and should not be treated as missing personal information.

The original Nobel JSON files are preserved unchanged. Missing birth-location values are documented for further investigation during the cleaning stage.

## 6. Wikipedia Manifest and Profiling Information

- Raw file: wikipedia_nobel_laureates_by_country.html
- File size: 634,136 bytes
- Format: HTML
- Extracted tables: 11
- Total rows across extracted tables: 125
- Main country table: Table 5
- Main table rows: 84
- Main table columns: 2
- Non-empty country rows: 83
- Completely empty rows in main table: 1
- Duplicate country names in main table: 0
- Missing cells across all extracted tables: 26
- Missing cells in main country table: 2
- Manifest recorded at (UTC): 2026-12-05T01:41:11.624873+00:00

### Wikipedia SHA-256 Checksum

| File | SHA-256 |
|---|---|
| wikipedia_nobel_laureates_by_country.html | 3e4b5b1b6f4e8997219aab634914d61ea8ee90f1bffb1f051f9da145ad30bf05 |

The 2 missing cells in the main country table belong to one completely empty row. The remaining missing cells across the extracted tables include auxiliary and navigation tables, and should not be treated as missing country records.

The original HTML snapshot is preserved unchanged and is used for offline profiling.

## 7. Notes Before Final Submission

- The Nobel Prize API licence and applicable Wikipedia attribution requirements must be verified before final submission.
- All original raw files must remain unchanged.
- SHA-256 hashes are used to verify the integrity of the downloaded raw files.
- The recorded timestamp represents when the manifest entry was generated, not necessarily the original source publication or download time.
- The main Wikipedia country table contains 83 non-empty country rows; the total of 125 rows refers to all 11 extracted HTML tables.
- No missing retrieval counts, timestamps, or licence details should be estimated or invented.
- Profiling describes the original raw data before cleaning. Any cleaning or transformation should be documented separately.