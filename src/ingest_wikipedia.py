
import csv
import hashlib
from pathlib import Path
from datetime import datetime, timezone


# 1. Define project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_DIR = PROJECT_ROOT / "data" / "raw"
WIKIPEDIA_DIR = RAW_DIR / "wikipedia"

HTML_FILE = WIKIPEDIA_DIR / "wikipedia_nobel_laureates_by_country.html"
MANIFEST_FILE = RAW_DIR / "MANIFEST.csv"


# 2. Calculate SHA-256 hash
def calculate_sha256(file_path):

    sha256_hash = hashlib.sha256()

    with open(file_path, "rb") as file:
        for chunk in iter(lambda: file.read(4096), b""):
            sha256_hash.update(chunk)

    return sha256_hash.hexdigest()


# 3. Ingest Wikipedia data
def ingest_wikipedia():

    # Check if HTML file exists
    if not HTML_FILE.exists():
        print("Error: Wikipedia HTML file was not found!")
        print(f"Expected location: {HTML_FILE}")
        return

    # Read file information
    file_size = HTML_FILE.stat().st_size

    if file_size == 0:
        print("Error: Wikipedia HTML file is empty!")
        return

    # Calculate file hash
    file_hash = calculate_sha256(HTML_FILE)

    # Record timestamp
    recorded_at = datetime.now(timezone.utc).isoformat()

    # Prepare manifest record
    new_record = {
        "file_name": HTML_FILE.name,
        "relative_path": str(
            HTML_FILE.relative_to(PROJECT_ROOT)
        ).replace("/", "\\"),
        "size_bytes": file_size,
        "sha256": file_hash,
        "recorded_at_utc": recorded_at,
        "rows": "",
        "columns": ""
    }

    # Read existing manifest
    fieldnames = [
        "file_name",
        "relative_path",
        "size_bytes",
        "sha256",
        "recorded_at_utc",
        "rows",
        "columns"
    ]

    existing_records = []

    if MANIFEST_FILE.exists():

        with open(
            MANIFEST_FILE,
            "r",
            encoding="utf-8-sig",
            newline=""
        ) as file:

            reader = csv.DictReader(file)
            existing_records = list(reader)

    # Avoid duplicate entries for the same file
    existing_records = [
        record for record in existing_records
        if record.get("relative_path", "").replace("/", "\\").lower()
        != new_record["relative_path"].lower()
    ]

    existing_records.append(new_record)

    # Update manifest
    with open(
        MANIFEST_FILE,
        "w",
        encoding="utf-8",
        newline=""
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(existing_records)

    print("Wikipedia ingestion completed successfully!")
    print(f"File: {HTML_FILE.name}")
    print(f"File size: {file_size} bytes")
    print(f"SHA-256: {file_hash}")
    print(f"Manifest updated: {MANIFEST_FILE}")
    print(f"Total files in manifest: {len(existing_records)}")


# 4. Run the function
if __name__ == "__main__":
    ingest_wikipedia()
