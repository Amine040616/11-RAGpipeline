# ingestion/ingestion_service.py

import hashlib

from ingestion.loaders.pdf_loader import PDFLoader
from ingestion.loaders.docx_loader import DOCXLoader
from ingestion.loaders.md_loader import MDLoader
from ingestion.loaders.txt_loader import TXTLoader
from ingestion.loaders.url_loader import URLLoader

from ingestion.chunkers.chunker import Chunker
from ingestion.processors.metadata_extractor import MetadataExtractor

from database_models.chunk import Chunk
from repositories.chunk_repository import ChunkRepository

from indexing.services.embedding_service import EmbeddingService
from indexing.stores.faiss_store import FaissStore


class IngestionService:

    def __init__(self, db_session):

        self.db = db_session
        self.repo = ChunkRepository(db_session)

        self.embedder = EmbeddingService()

        self.faiss = FaissStore(
            self.embedder.embedding_dimension
        )

        self.chunker = Chunker()
        self.metadata = MetadataExtractor()

        self.loaders = {
            "pdf": PDFLoader(),
            "docx": DOCXLoader(),
            "md": MDLoader(),
            "txt": TXTLoader(),
            "url": URLLoader(),
        }

    def process_file(self, file_path: str, source_type: str = "pdf"):
        loader = self.loaders[source_type]
        text = loader.load(file_path)

        return self._process(text, file_path, source_type)

    def process_url(self, url: str):
        text = self.loaders["url"].load(url)
        return self._process(text, url, "url")

    # ─────────────────────────────────────────────
    # HASHING
    # ─────────────────────────────────────────────

    def _hash_chunk(self, text: str, source: str) -> str:
        return hashlib.md5(
            (text + source).encode("utf-8")
        ).hexdigest()

    # ─────────────────────────────────────────────
    # CORE PIPELINE
    # ─────────────────────────────────────────────

    def _process(self, text: str, source: str, source_type: str):

        chunks_text = self.chunker.chunk(text)

        if not chunks_text:
            return [], []

        embeddings = self.embedder.embed(chunks_text)

        results = []
        vector_ids = []

        for i, (chunk_text, embedding) in enumerate(zip(chunks_text, embeddings)):

            chunk_hash = self._hash_chunk(chunk_text, source)

            # ✅ SAFE DEDUP CHECK (DB-first)
            existing = self.repo.get_by_hash(chunk_hash)
            if existing:
                continue

            metadata = self.metadata.extract(
                chunk_text,
                source,
                source_type
            )

            chunk = Chunk(
                document_id=None,
                content=chunk_text,
                chunk_index=i,
                embedding_id=None,
                source=source,
                metadata_json=metadata,
                chunk_hash=chunk_hash
            )

            # 1. persist chunk first
            self.db.add(chunk)
            self.db.flush()

            # 2. assign embedding id
            chunk.embedding_id = str(chunk.id)

            # 3. commit only AFTER embedding id exists
            self.db.commit()

            # 4. FAISS sync
            self.faiss.add(
                int(chunk.embedding_id),
                embedding
            )

            results.append(chunk)
            vector_ids.append(int(chunk.embedding_id))

        # persist FAISS index once per ingestion batch
        self.faiss.save()

        return results, vector_ids