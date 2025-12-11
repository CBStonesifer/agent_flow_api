from fastapi import APIRouter
from pydantic import BaseModel

from app.ai.queryBuilder import generate_query, GeneratedQuery

router = APIRouter(prefix="/query", tags=["query"])


class QueryRequest(BaseModel):
    user_request: str


@router.post("/generate", response_model=GeneratedQuery)
async def generate_query_endpoint(request: QueryRequest) -> GeneratedQuery:
    return await generate_query(request.user_request)