from pydantic import BaseModel
from typing import List


class QueryResponse(BaseModel):
    query: str
    answer: str
    citations: List[str]