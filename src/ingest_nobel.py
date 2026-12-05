
from pathlib import Path
from datetime import datetime, timezone
import requests
import time
import sys

# =====================================
# 1. Project paths
# =====================================

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw" / "nobel"

RAW_DIR.mkdir(parents=True, exist_ok=True)

# =====================================
# 2. API settings
# =====================================

API_URL = "https://api.nobelprize.org/2.1/laureates"
LIMIT = 1000

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 "
        "(Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 "
        "(KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json"
}

# =====================================
# 3. Download information
# =====================================

retrieved_at = datetime.now(timezone.utc).isoformat()

print("Starting Nobel API download...")
print("Retrieval time (UTC):", retrieved_at)
print("Output folder:", RAW_DIR)

offset = 0
page_number = 1
total_downloaded = 0

# =====================================
# 4. Download all pages
# =====================================

try:

    with requests.Session() as session:

        session.headers.update(HEADERS)

        while True:

            params = {
                "limit": LIMIT,
                "offset": offset
            }

            print(f"\nRequesting page {page_number}...")
            print("Offset:", offset)

            response = session.get(
                API_URL,
                params=params,
                timeout=60
            )

            if response.status_code != 200:

                print("\nAPI request failed!")
                print("Status code:", response.status_code)
                print("Response message:")
                print(response.text[:1000])

                response.raise_for_status()

            data = response.json()

            laureates = data.get("laureates", [])

            if not laureates:
                print("\nNo more laureates found.")
                break

            # Save original JSON response
            file_path = (
                RAW_DIR /
                f"laureates_page_{page_number}.json"
            )

            with open(file_path, "wb") as file:
                file.write(response.content)

            page_count = len(laureates)
            total_downloaded += page_count

            print(
                f"Page {page_number} saved successfully!"
            )
            print("Laureates in this page:", page_count)

            offset += page_count
            page_number += 1

            # Avoid sending requests too quickly
            time.sleep(1)

    # =================================
    # 5. Final summary
    # =================================

    print("\n=================================")
    print("NOBEL API DOWNLOAD COMPLETED")
    print("=================================")

    print("Total laureates downloaded:", total_downloaded)
    print("Total pages downloaded:", page_number - 1)
    print("Retrieval time (UTC):", retrieved_at)
    print("Saved location:", RAW_DIR)

except requests.exceptions.HTTPError as error:

    print("\nHTTP ERROR:", error)
    sys.exit(1)

except requests.exceptions.RequestException as error:

    print("\nCONNECTION ERROR:", error)
    sys.exit(1)

except ValueError as error:

    print("\nJSON ERROR:", error)
    sys.exit(1)
