# Developer Lead Search

A small Python project that combines two existing pipelines:

- GitHub Scraper
- DEV Community pipeline

It exposes a FastAPI endpoint that runs both pipelines, reads their outputs, merges the results, scores them, and returns a ranked list of developers.

## What you get

- `GET /search?query=...&limit=...`
- Swagger UI at `/docs`
- GitHub output written to `temp/github_users.json`
- DEV pipeline output written to `temp/dev_users.csv`

## Project Layout

- `api/` FastAPI app, routing, orchestration
- `services/` wrappers that run the pipelines and load output files
- `github_scraper/` Scrapy-based GitHub crawler
- `dev_pipeline/` DEV Community pipeline
- `temp/` generated runtime outputs

## Setup

### 1. Create a virtual environment

```powershell
cd C:\Users\aakash09\Desktop\advanced_search
python -m venv .venv
.venv\Scripts\Activate.ps1
```

If `python` is not on PATH, use the bundled runtime:

```powershell
C:\Users\aakash09\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m venv .venv
.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

Or with the bundled runtime:

```powershell
C:\Users\aakash09\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe -m pip install -r requirements.txt
```

## Run the API

From the repository root:

```powershell
uvicorn api.main:app --reload
```

Then open:

- `http://127.0.0.1:8000/docs`

## Use the Search Endpoint

Example:

```text
http://127.0.0.1:8000/search?query=flutter%20developer&limit=20
```

What happens on each request:

1. FastAPI receives the request.
2. The orchestrator runs the GitHub scraper.
3. The orchestrator runs the DEV pipeline.
4. The API reads `temp/github_users.json` and `temp/dev_users.csv`.
5. Results are merged and ranked.
6. The top matches are returned as JSON.

## Run Pipelines Manually

### GitHub scraper

```powershell
cd github_scraper
scrapy crawl github_users
```

### Dev pipeline

```powershell
cd dev_pipeline
python main.py
```

## Notes

- This project is intentionally lightweight.
- No database is used.
- No async orchestration is used.
- The output files are generated on demand in `temp/`.
