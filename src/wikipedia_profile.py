
from pathlib import Path
import pandas as pd


# ==========================================
# 1. Define Project Paths
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

HTML_FILE = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "wikipedia"
    / "wikipedia_nobel_laureates_by_country.html"
)

REPORT_FILE = PROJECT_ROOT / "reports" / "wikipedia_profile.md"


# ==========================================
# 2. Wikipedia Profiling Function
# ==========================================

def profile_wikipedia():

    # Check if the raw HTML file exists
    if not HTML_FILE.exists():
        print("Error: Wikipedia HTML file was not found!")
        print(f"Expected location: {HTML_FILE}")
        return

    print("Loading Wikipedia HTML file...")

    # Extract all HTML tables from the saved page
    tables = pd.read_html(HTML_FILE)

    print("Wikipedia data loaded successfully!")

    # Prepare report
    report = []
    report.append("# Wikipedia Data Profiling Report\n")

    report.append(f"Total tables found: {len(tables)}\n")

    total_rows = 0
    total_missing = 0

    # ==========================================
    # 3. Profile Every Table
    # ==========================================

    for i, df in enumerate(tables, start=1):

        rows, columns = df.shape
        missing = int(df.isna().sum().sum())
        duplicates = int(df.duplicated().sum())

        total_rows += rows
        total_missing += missing

        report.append(f"## Table {i}\n")
        report.append(f"- Rows: {rows}")
        report.append(f"- Columns: {columns}")
        report.append(f"- Missing values: {missing}")
        report.append(f"- Duplicate rows: {duplicates}")
        report.append(f"- Column names: {list(df.columns)}\n")

    # ==========================================
    # 4. Inspect Main Country Table (Table 5)
    # ==========================================

    if len(tables) < 5:
        print("Error: Main country table (Table 5) was not found!")
        return

    main_table = tables[4]

    print("\nMain Wikipedia Table Preview:")
    print(main_table.head(10).to_string(index=False))

    print("\nRows with Missing Values:")
    print(
        main_table[main_table.isna().any(axis=1)].to_string(index=False)
    )

    # ==========================================
    # 5. Main Table Quality Checks
    # ==========================================

    empty_rows = int(main_table.isna().all(axis=1).sum())

    valid_country_rows = int(main_table["Country"].notna().sum())

    duplicate_countries = int(
        main_table["Country"].dropna().duplicated().sum()
    )

    print("\nMain Table Quality Check:")

    print("Total rows:", len(main_table))
    print("Completely empty rows:", empty_rows)
    print("Valid country rows:", valid_country_rows)
    print("Duplicate country names:", duplicate_countries)

    print("\nLast 5 rows:")
    print(main_table.tail().to_string(index=False))

    # ==========================================
    # 6. Add Main Table Findings to Report
    # ==========================================

    report.append("## Main Country Table Analysis (Table 5)\n")

    report.append(f"- Total rows: {len(main_table)}")
    report.append(f"- Total columns: {len(main_table.columns)}")
    report.append(f"- Completely empty rows: {empty_rows}")
    report.append(f"- Valid country rows: {valid_country_rows}")
    report.append(f"- Missing values: {int(main_table.isna().sum().sum())}")
    report.append(f"- Duplicate country names: {duplicate_countries}\n")

    report.append("### Main Table Column Names\n")
    report.append(str(list(main_table.columns)) + "\n")

    report.append("### Rows with Missing Values\n")
    missing_rows = main_table[main_table.isna().any(axis=1)]

    if missing_rows.empty:
        report.append("No rows with missing values.\n")
    else:
        report.append(missing_rows.to_string(index=False) + "\n")

    # ==========================================
    # 7. Overall Summary
    # ==========================================

    report.append("## Overall Summary\n")
    report.append(f"- Total tables: {len(tables)}")
    report.append(f"- Total rows across tables: {total_rows}")
    report.append(f"- Total missing values across tables: {total_missing}")

    # ==========================================
    # 8. Save Profiling Report
    # ==========================================

    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)

    REPORT_FILE.write_text(
        "\n".join(report),
        encoding="utf-8"
    )

    print("\nWikipedia profiling completed successfully!")
    print(f"Tables found: {len(tables)}")
    print(f"Total rows across tables: {total_rows}")
    print(f"Total missing values: {total_missing}")
    print(f"Report saved to: {REPORT_FILE}")


# ==========================================
# 9. Run the Program
# ==========================================

if __name__ == "__main__":
    profile_wikipedia()
