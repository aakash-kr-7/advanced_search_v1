from fastapi import APIRouter, HTTPException, Query

from orchestrator import search_developers


router = APIRouter()


@router.get("/search")
def search(query: str = Query(...), limit: int = 20):
    if not query or not query.strip():
        raise HTTPException(status_code=400, detail="query cannot be empty")

    results = search_developers(query=query.strip(), limit=limit)
    return {
        "query": query.strip(),
        "limit": limit,
        "count": len(results),
        "results": results,
    }
