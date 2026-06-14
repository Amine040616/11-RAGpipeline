from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.session import get_db
from generation.generator.rag_generator import RAGGenerator
from retrieval.hybrid.hybrid_retriever import HybridRetriever

router = APIRouter()


@router.post("/")
def query_rag(payload: dict, db: Session = Depends(get_db)):

    query = payload.get("query")
    debug = bool(payload.get("debug", False))

    if not query:
        raise HTTPException(
            status_code=400,
            detail="Missing required field: query",
        )

    retriever = HybridRetriever(db)
    retrieved = retriever.retrieve(query, debug=debug)

    if not retrieved:
        return {
            "query": query,
            "answer": "No relevant context was found.",
            "citations": [],
        }

    context_chunks = retrieved["results"] if debug else retrieved

    generator = RAGGenerator(db)
    result = generator.generate(query, context_chunks)

    response = {
        "query": query,
        "answer": result["answer"],
        "citations": result["citations"],
    }

    if debug:
        response["debug"] = retrieved["debug"]

    return response