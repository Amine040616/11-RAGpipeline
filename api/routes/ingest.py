from pathlib import Path

from fastapi import (
    APIRouter,
    Depends,
    UploadFile,
    File,
    HTTPException,
)

from sqlalchemy.orm import Session

from database.session import get_db
from ingestion.ingestion_service import IngestionService

from config.constants import (
    SUPPORTED_FILE_EXTENSIONS,
)

router = APIRouter()


@router.post("/")
def ingest_file(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):

    extension = (
        Path(file.filename)
        .suffix
        .lower()
    )

    if extension not in SUPPORTED_FILE_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=(
                f"Unsupported file type: {extension}. "
                f"Supported: {SUPPORTED_FILE_EXTENSIONS}"
            ),
        )

    file_path = (
        f"storage/documents/{file.filename}"
    )

    with open(file_path, "wb") as f:
        f.write(file.file.read())

    source_type = extension.replace(".", "")

    ingestion = IngestionService(db)

    results, vector_ids = ingestion.process_file(
        file_path=file_path,
        source_type=source_type,
    )

    return {
        "status": "success",
        "filename": file.filename,
        "source_type": source_type,
        "chunks_indexed": len(results),
        "vector_ids": vector_ids,
    }