from fastapi import APIRouter
from indexing.stores.faiss_store import FaissStore

router = APIRouter()


@router.get("/")
def health_check():

    return {
        "status": "ok",
        "faiss_index_exists": FaissStore.INDEX_FILE.exists(),
        "embedding_service": "active",
        "retrieval_engine": "active"
    }