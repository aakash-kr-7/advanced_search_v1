from pathlib import Path
import csv
import sys

BASE_DIR = Path(__file__).resolve().parent
TEMP_DIR = BASE_DIR.parent / "temp"
TEMP_DIR.mkdir(exist_ok=True)

if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from dev_api import get_user  # noqa: E402
from website_parser import extract_website_data  # noqa: E402


OUTPUT_PATH = TEMP_DIR / "dev_users.csv"


def main():
    print("[dev_pipeline] start")

    user = get_user("shubhradev") or {}
    website = user.get("website_url")
    website_data = extract_website_data(website) if website else None

    row = {
        "name": user.get("name", ""),
        "username": user.get("username", ""),
        "website": website or "",
        "emails": ",".join((website_data or {}).get("emails", [])),
        "links": ",".join((website_data or {}).get("links", [])),
    }

    with OUTPUT_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(row.keys()))
        writer.writeheader()
        writer.writerow(row)

    print(f"[dev_pipeline] wrote {OUTPUT_PATH}")
    print("[dev_pipeline] end")


if __name__ == "__main__":
    main()
