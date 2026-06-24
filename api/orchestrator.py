from pathlib import Path
import csv
import json
import subprocess

from services.github_service import run_github_scraper, github_output_path
from services.dev_service import run_dev_pipeline, dev_output_path


BASE_DIR = Path(__file__).resolve().parent.parent


def _text_score(query, *values):
    query_terms = [term for term in query.lower().split() if term]
    text = " ".join(str(value or "") for value in values).lower()
    score = 0
    for term in query_terms:
        if term in text:
            score += 1
    return score


def _load_json(path):
    try:
        if not path.exists():
            return []
        with path.open(encoding="utf-8") as f:
            data = json.load(f)
        return data if isinstance(data, list) else []
    except Exception:
        return []


def _load_csv(path):
    try:
        if not path.exists():
            return []
        with path.open(encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))
    except Exception:
        return []


def search_developers(query, limit=20):
    print(f"[api] search start: {query}")
    run_github_scraper()
    run_dev_pipeline()

    github_users = _load_json(github_output_path())
    dev_users = _load_csv(dev_output_path())

    results = []

    for user in github_users:
        results.append(
            {
                "source": "github",
                "name": user.get("name", ""),
                "username": user.get("username", ""),
                "bio": user.get("bio", ""),
                "company": user.get("company", ""),
                "location": user.get("location", ""),
                "profile_url": user.get("profile_url", ""),
                "score": _text_score(query, user.get("name"), user.get("username"), user.get("bio"), user.get("company"), user.get("location")),
            }
        )

    for user in dev_users:
        results.append(
            {
                "source": "devcommunity",
                "name": user.get("name", ""),
                "username": user.get("username", ""),
                "bio": user.get("links", ""),
                "company": "",
                "location": "",
                "profile_url": user.get("website", ""),
                "score": _text_score(query, user.get("name"), user.get("username"), user.get("website"), user.get("emails"), user.get("links")),
            }
        )

    results.sort(key=lambda item: item["score"], reverse=True)
    ranked = results[: max(limit, 0)]
    print(f"[api] search end: {len(ranked)} results")
    return ranked
