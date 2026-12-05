
from pathlib import Path
import pandas as pd

# 1. Project paths
ROOT = Path(__file__).resolve().parent.parent
WORLD_BANK_DIR = ROOT / "data" / "raw" / "world_bank"
REPORTS_DIR = ROOT / "reports"

REPORTS_DIR.mkdir(parents=True, exist_ok=True)

# 2. Find the main World Bank CSV
csv_files = [
    file for file in WORLD_BANK_DIR.glob("*.csv")
    if "SP.POP.TOTL" in file.name
    and "Metadata" not in file.name
]

if not csv_files:
    raise FileNotFoundError("World Bank population CSV not found.")

csv_path = csv_files[0]

# 3. Read the original data
df = pd.read_csv(
    csv_path,
    skiprows=4,
    encoding="utf-8-sig",
    low_memory=False
)

# 4. Basic profiling
rows, columns = df.shape
missing_values = df.isnull().sum()
total_missing = int(missing_values.sum())
duplicate_rows = int(df.duplicated().sum())

# Identify year columns
year_columns = [
    col for col in df.columns
    if str(col).isdigit()
]

# 5. Generate the report
report = [
    "# World Bank Data Profiling Report",
    "",
    "## 1. Dataset Overview",
    f"- Number of rows: {rows}",
    f"- Number of columns: {columns}",
    f"- Number of year columns: {len(year_columns)}",
    "",
    "## 2. Missing Values",
    f"- Total missing values: {total_missing}",
    "",
    "### Missing values by column",
]

for column, count in missing_values.items():
    if count > 0:
        report.append(f"- {column}: {count}")

report.extend([
    "",
    "## 3. Duplicate Records",
    f"- Number of duplicated rows: {duplicate_rows}",
    "",
    "## 4. Data Types",
])

for column, dtype in df.dtypes.items():
    report.append(f"- {column}: {dtype}")

report.extend([
    "",
    "## 5. Numerical Summary",
    "```",
    df[year_columns].describe().to_string(),
    "```",
    "",
    "## 6. Notes",
    "- The original raw dataset was not modified.",
    "- The dataset was read using skiprows=4.",
    "- Regional aggregates and missing values require further investigation.",
])

# 6. Save report
report_path = REPORTS_DIR / "world_bank_profile.md"
report_path.write_text("\n".join(report), encoding="utf-8")

print("Data profiling completed successfully!")
print("Rows:", rows)
print("Columns:", columns)
print("Missing values:", total_missing)
print("Duplicate rows:", duplicate_rows)
print("Report saved to:", report_path)
