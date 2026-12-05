
from pathlib import Path
import json
from collections import Counter

# =====================================
# 1. Project paths
# =====================================

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw" / "nobel"
REPORT_DIR = ROOT / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

# =====================================
# 2. Load all Nobel JSON pages
# =====================================

all_laureates = []

json_files = sorted(RAW_DIR.glob("laureates_page_*.json"))

if not json_files:
    raise FileNotFoundError("No Nobel JSON files found!")

for file_path in json_files:
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    laureates = data.get("laureates", [])
    all_laureates.extend(laureates)

print("Nobel data loaded successfully!")

# =====================================
# 3. Basic profiling
# =====================================

total_rows = len(all_laureates)

ids = [
    item.get("id")
    for item in all_laureates
    if item.get("id") is not None
]

duplicate_ids = len(ids) - len(set(ids))

total_prizes = sum(
    len(item.get("nobelPrizes") or [])
    for item in all_laureates
)

# =====================================
# 4. Missing values
# =====================================

fields = [
    "id",
    "knownName",
    "givenName",
    "familyName",
    "fullName",
    "gender",
    "birth",
    "nobelPrizes"
]

missing = {}

for field in fields:
    missing[field] = sum(
        1 for item in all_laureates
        if item.get(field) is None
        or item.get(field) == {}
        or item.get(field) == []
        or item.get(field) == ""
    )

# =====================================
# 5. Birth information profiling
# =====================================

missing_birth_date = 0
missing_birth_city = 0
missing_birth_country = 0
missing_birth_country_now = 0

for item in all_laureates:

    birth = item.get("birth") or {}
    place = birth.get("place") or {}

    if not birth.get("date"):
        missing_birth_date += 1

    if not place.get("city"):
        missing_birth_city += 1

    if not place.get("country"):
        missing_birth_country += 1

    if not place.get("countryNow"):
        missing_birth_country_now += 1

# =====================================
# 6. Gender distribution
# =====================================

gender_counts = Counter(
    item.get("gender", "Missing")
    for item in all_laureates
)

# =====================================
# 7. Prize category distribution
# =====================================

category_counts = Counter()

for item in all_laureates:
    for prize in item.get("nobelPrizes") or []:

        category = prize.get("category", {})

        if isinstance(category, dict):
            category_name = (
                category.get("en", "Unknown")
            )
        else:
            category_name = str(category)

        category_counts[category_name] += 1

# =====================================
# 8. Create profiling report
# =====================================

report = []

report.append("# Nobel API Data Profiling Report\n")

report.append("## 1. Dataset Overview\n")
report.append(f"- Source files: {len(json_files)}")
report.append(f"- Total laureates: {total_rows}")
report.append(f"- Unique IDs: {len(set(ids))}")
report.append(f"- Duplicate IDs: {duplicate_ids}")
report.append(f"- Total prize records: {total_prizes}\n")

report.append("## 2. Missing Values\n")

for field, count in missing.items():
    report.append(f"- {field}: {count}")

report.append("\n## 3. Birth Information Missing Values\n")
report.append(f"- Missing birth date: {missing_birth_date}")
report.append(f"- Missing birth city: {missing_birth_city}")
report.append(f"- Missing birth country: {missing_birth_country}")
report.append(
    f"- Missing current birth country: {missing_birth_country_now}"
)

report.append("\n## 4. Gender Distribution\n")

for gender, count in gender_counts.items():
    report.append(f"- {gender}: {count}")

report.append("\n## 5. Prize Category Distribution\n")

for category, count in category_counts.items():
    report.append(f"- {category}: {count}")

report.append("\n## 6. Notes\n")
report.append(
    "- One laureate may have multiple Nobel Prize records."
)
report.append(
    "- Missing values should be investigated before cleaning."
)
report.append(
    "- Raw JSON files were preserved without modification."
)

report_path = REPORT_DIR / "nobel_profile.md"

with open(report_path, "w", encoding="utf-8") as file:
    file.write("\n".join(report))

# =====================================
# 9. Print results
# =====================================

print("\nNobel profiling completed successfully!")
print("Total laureates:", total_rows)
print("Unique IDs:", len(set(ids)))
print("Duplicate IDs:", duplicate_ids)
print("Total prize records:", total_prizes)
print("Report saved to:", report_path)


# =====================================
# 10. Identify Organizations
# =====================================

organizations = [
    item for item in all_laureates
    if item.get("orgName") is not None
]

people = [
    item for item in all_laureates
    if item.get("orgName") is None
]

print("\nOrganization Analysis")
print("---------------------")

print("Total organizations:", len(organizations))
print("Total people:", len(people))

print("\nOrganization examples:")

for org in organizations[:5]:
    print(org.get("orgName"))

# Check missing gender among people only
missing_gender_people = sum(
    1 for item in people
    if not item.get("gender")
)

print(
    "\nPeople with missing gender:",
    missing_gender_people
)


# =====================================
# 11. Missing Birth Data in People Only
# =====================================

print("\nPeople Birth Data Quality")
print("-------------------------")

birth_fields = {
    "Birth Date": lambda item: (item.get("birth") or {}).get("date"),
    "Birth City": lambda item: (
        (item.get("birth") or {}).get("place") or {}
    ).get("city"),
    "Birth Country": lambda item: (
        (item.get("birth") or {}).get("place") or {}
    ).get("country"),
    "Current Birth Country": lambda item: (
        (item.get("birth") or {}).get("place") or {}
    ).get("countryNow")
}

for field_name, getter in birth_fields.items():

    missing_count = sum(
        1 for item in people
        if not getter(item)
    )

    print(f"{field_name}: {missing_count}")

# =====================================
# 12. Identify People with Missing Birth Data
# =====================================

print("\nPeople with Missing Birth Information")
print("--------------------------------------")

for item in people:

    birth = item.get("birth") or {}
    place = birth.get("place") or {}

    missing_fields = []

    if not place.get("city"):
        missing_fields.append("Birth City")

    if not place.get("country"):
        missing_fields.append("Birth Country")

    if not place.get("countryNow"):
        missing_fields.append("Current Birth Country")

    if missing_fields:

        name = (
            item.get("fullName", {}).get("en")
            or item.get("knownName", {}).get("en")
            or "Unknown"
        )

        print(
            f"ID: {item.get('id')} | "
            f"Name: {name} | "
            f"Missing: {', '.join(missing_fields)}"
        )
