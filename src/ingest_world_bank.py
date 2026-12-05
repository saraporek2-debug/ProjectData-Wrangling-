
from pathlib import Path
from datetime import datetime, timezone
import hashlib

import pandas as pd


# 1. Project paths
ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
WORLD_BANK_DIR = RAW_DIR / "world_bank"
MANIFEST_PATH = RAW_DIR / "MANIFEST.csv"


# 2. Calculate SHA-256 for a file
def calculate_sha256(file_path):
    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(8192), b""):
            sha256.update(chunk)

    return sha256.hexdigest()


# 3. Check that the World Bank folder exists
if not WORLD_BANK_DIR.exists():
    raise FileNotFoundError(
        f"World Bank folder not found: {WORLD_BANK_DIR}"
    )


# 4. Find the main population CSV
main_csv_files = [
    file for file in WORLD_BANK_DIR.glob("*.csv")
    if "SP.POP.TOTL" in file.name
    and "Metadata" not in file.name
]

if not main_csv_files:
    raise FileNotFoundError(
        "Main World Bank population CSV was not found. "
        "Check the file name and folder."
    )

main_csv = main_csv_files[0]


# 5. Read the population data
print("Reading World Bank population data...")

df = pd.read_csv(
    main_csv,
    skiprows=4,
    encoding="utf-8-sig",
    low_memory=False
)

print("World Bank data loaded successfully!")
print("Shape:", df.shape)
print("\nFirst five rows:")
print(df.head())


# 6. Create a manifest for all files in data/raw
manifest_rows = []
recorded_at = datetime.now(timezone.utc).isoformat()

raw_files = [
    file for file in RAW_DIR.rglob("*")
    if file.is_file() and file.name != "MANIFEST.csv"
]

for file_path in sorted(raw_files):
    relative_path = file_path.relative_to(ROOT)

    row = {
        "file_name": file_path.name,
        "relative_path": str(relative_path),
        "size_bytes": file_path.stat().st_size,
        "sha256": calculate_sha256(file_path),
        "recorded_at_utc": recorded_at,
        "rows": None,
        "columns": None
    }

    if file_path == main_csv:
        row["rows"] = df.shape[0]
        row["columns"] = df.shape[1]

    manifest_rows.append(row)


# 7. Save MANIFEST.csv
manifest = pd.DataFrame(manifest_rows)
manifest.to_csv(MANIFEST_PATH, index=False)

print("\nManifest created successfully!")
print("Files recorded:", len(manifest_rows))
print("Manifest location:", MANIFEST_PATH)
print("\nSHA-256 values:")
print(manifest[["file_name", "sha256"]].to_string(index=False))
