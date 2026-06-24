from pathlib import Path
import json
import subprocess


BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_PATH = BASE_DIR / "temp" / "github_users.json"


def github_output_path():
    return OUTPUT_PATH


def run_github_scraper():
    try:
        OUTPUT_PATH.parent.mkdir(exist_ok=True)
        subprocess.run(
            ["scrapy", "crawl", "github_users", "-O", str(OUTPUT_PATH)],
            cwd=str(BASE_DIR / "github_scraper"),
            check=True,
        )
    except Exception as exc:
        print(f"[github_service] scraper failed: {exc}")

    try:
        if not OUTPUT_PATH.exists():
            return []
        with OUTPUT_PATH.open(encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except Exception as exc:
        print(f"[github_service] read failed: {exc}")
        return []
