# Nobel Prizes & Laureates Dataset

## 1. Question
This project builds one prize-level dataset of Nobel laureates containing birth country, current country name, gender, age at award, prize share, and the corresponding country population.

It also compares country-level laureate counts with the Wikipedia list of Nobel laureates by country.

## 2. Sources
The project uses three sources:

1. **Nobel Prize API v2.1** — laureate and prize records. Known issues: nested records, multiple prizes per laureate, organizations mixed with people, and historical/current country names.
2. **Wikipedia: Nobel laureates by country** — country-level comparison source. Known issues: footnote markers, laureates listed under multiple countries, and historical country names.
3. **World Bank Population (SP.POP.TOTL)** — population by country and year. Known issues: metadata lines before the header, years stored in separate columns, and regional aggregates mixed with countries.

See `reports/source_evaluation.md` for the source evaluation.

## 3. How to run
1. Create and activate a virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Review `config.yaml`, especially `project_filter`.
4. Run the complete pipeline:
   ```bash
   python -m src.pipeline
   ```

No API key is expected for the Nobel Prize API. Network access is required for source retrieval. If the instructor supplies a local World Bank CSV, put it in `data/raw/world_bank/` and update its path in `config.yaml`.

## 4. Row counts
The pipeline should report raw, rejected, and final row counts for each source in `reports/` and logs. Counts must reconcile:
`raw rows = accepted rows + rejected rows` (after documenting any source-specific exclusions).

Fill in the exact counts after running the pipeline.

## 5. Key cleaning decisions
Document 5–8 decisions here, including:
- how organizations are identified and separated from people;
- how historical country names are mapped to current names;
- how incomplete birth dates are handled;
- how missing values and duplicates are treated;
- how regional World Bank aggregates are removed;
- how Wikipedia footnotes and multiple-country listings are handled;
- how fuzzy matching is used, if any, including its threshold.

## 6. Figures
Add the six required figures to `reports/figures/`. Write one finding below each figure in `reports/visualization_notes.md`:
1. Laureates per decade by category.
2. Age at award by category.
3. Top 15 countries by laureates per 10 million people.
4. Missing-value share per column, before and after cleaning.
5. Age at award before and after cleaning.
6. Main merge: matched rows versus rows found in only one source.

## 7. Limitations
Document what the data cannot tell us and known problems, including incomplete birth dates, ambiguous historical borders/country attribution, differences in counting rules between Nobel and Wikipedia, and missing population values.

## 8. Team roles
| Member | Responsibility | Owned files |
|---|---|---|
| Person 1 | Nobel API ingestion and prize-level flattening | `src/ingest_nobel.py` |
| Person 2 | World Bank ingestion and population reshaping | `src/ingest_world_bank.py` |
| Person 3 | Wikipedia scraping and country comparison | `src/ingest_wikipedia.py`, comparison module |
| Person 4 | Entity cleaning and historical country mapping | `src/clean_entities.py`, `data/interim/country_mapping.csv` |
| Person 5 | Date processing, age calculation, and motivation keywords | `src/transform_dates_text.py` |
| Person 6 | Integration, validation, and final outputs | `src/integrate_validate.py`, `src/pipeline.py` |

Update names and ownership if the team changes the division of work.
