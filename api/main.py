from pathlib import Path
import sys

from fastapi import FastAPI

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from routes import router


app = FastAPI(
    title="Developer Lead Search API",
    description="Search developers from GitHub and Dev Community, enrich and rank results",
)

app.include_router(router)
