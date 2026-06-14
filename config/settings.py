# ─────────────────────────────────────────────────────────────────────────────
# settings.py
#
# Responsibilities:
#   • Load configuration from .env
#   • Validate configuration values
#   • Expose strongly-typed settings
#   • Provide a single source of truth for configuration
#   • Support provider-aware validation
# ─────────────────────────────────────────────────────────────────────────────

from pydantic import Field, field_validator, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

from config.constants import (
    EnvironmentType,
    LLMProviderType,
    EmbeddingProviderType,
    RerankerProviderType,
)


class Settings(BaseSettings):
    """
    Central application settings.
    """

    # -------------------------------------------------------------------------
    # Application
    # -------------------------------------------------------------------------

    app_name: str = Field(..., alias="APP_NAME")
    app_version: str = Field(..., alias="APP_VERSION")

    environment: EnvironmentType = Field(
        ...,
        alias="ENVIRONMENT",
    )

    debug: bool = Field(..., alias="DEBUG")

    # -------------------------------------------------------------------------
    # API
    # -------------------------------------------------------------------------

    host: str = Field(..., alias="HOST")
    port: int = Field(..., alias="PORT")

    # -------------------------------------------------------------------------
    # LLM
    # -------------------------------------------------------------------------

    llm_provider: LLMProviderType = Field(
        ...,
        alias="LLM_PROVIDER",
    )

    groq_api_key: str | None = Field(
        default=None,
        alias="GROQ_API_KEY",
    )

    groq_model: str = Field(
        ...,
        alias="GROQ_MODEL",
    )

    # -------------------------------------------------------------------------
    # Embeddings
    # -------------------------------------------------------------------------

    embedding_provider: EmbeddingProviderType = Field(
        ...,
        alias="EMBEDDING_PROVIDER",
    )

    embedding_model: str = Field(
        ...,
        alias="EMBEDDING_MODEL",
    )

    embedding_device: str = Field(
        ...,
        alias="EMBEDDING_DEVICE",
    )

    # -------------------------------------------------------------------------
    # Reranker
    # -------------------------------------------------------------------------

    reranker_provider: RerankerProviderType = Field(
        ...,
        alias="RERANKER_PROVIDER",
    )

    reranker_model: str = Field(
        ...,
        alias="RERANKER_MODEL",
    )

    enable_reranking: bool = Field(
        ...,
        alias="ENABLE_RERANKING",
    )

    # -------------------------------------------------------------------------
    # Chunking
    # -------------------------------------------------------------------------

    pdf_chunk_size: int = Field(..., alias="PDF_CHUNK_SIZE")
    pdf_chunk_overlap: int = Field(..., alias="PDF_CHUNK_OVERLAP")

    docx_chunk_size: int = Field(..., alias="DOCX_CHUNK_SIZE")
    docx_chunk_overlap: int = Field(..., alias="DOCX_CHUNK_OVERLAP")

    txt_chunk_size: int = Field(..., alias="TXT_CHUNK_SIZE")
    txt_chunk_overlap: int = Field(..., alias="TXT_CHUNK_OVERLAP")

    md_chunk_size: int = Field(..., alias="MD_CHUNK_SIZE")
    md_chunk_overlap: int = Field(..., alias="MD_CHUNK_OVERLAP")

    # -------------------------------------------------------------------------
    # Retrieval
    # -------------------------------------------------------------------------

    top_k: int = Field(..., alias="TOP_K")

    rrf_k: int = Field(
        ...,
        alias="RRF_K",
    )

    vector_weight: float = Field(
        ...,
        alias="VECTOR_WEIGHT",
    )

    bm25_weight: float = Field(
        ...,
        alias="BM25_WEIGHT",
    )

    enable_mmr: bool = Field(
        ...,
        alias="ENABLE_MMR",
    )

    mmr_lambda: float = Field(
        ...,
        alias="MMR_LAMBDA",
    )

    # -------------------------------------------------------------------------
    # Ingestion
    # -------------------------------------------------------------------------

    max_upload_file_size_mb: int = Field(
        ...,
        alias="MAX_UPLOAD_FILE_SIZE_MB",
    )

    max_urls_per_request: int = Field(
        ...,
        alias="MAX_URLS_PER_REQUEST",
    )

    # -------------------------------------------------------------------------
    # Storage
    # -------------------------------------------------------------------------

    documents_dir: str = Field(
        ...,
        alias="DOCUMENTS_DIR",
    )

    chunks_dir: str = Field(
        ...,
        alias="CHUNKS_DIR",
    )

    embeddings_dir: str = Field(
        ...,
        alias="EMBEDDINGS_DIR",
    )

    faiss_index_dir: str = Field(
        ...,
        alias="FAISS_INDEX_DIR",
    )

    mappings_dir: str = Field(
        ...,
        alias="MAPPINGS_DIR",
    )

    cache_dir: str = Field(
        ...,
        alias="CACHE_DIR",
    )

    # -------------------------------------------------------------------------
    # Database
    # -------------------------------------------------------------------------

    database_url: str = Field(
        ...,
        alias="DATABASE_URL",
    )

    # -------------------------------------------------------------------------
    # Logging
    # -------------------------------------------------------------------------

    log_level: str = Field(..., alias="LOG_LEVEL")
    log_file: str = Field(..., alias="LOG_FILE")

    # -------------------------------------------------------------------------
    # Monitoring
    # -------------------------------------------------------------------------

    enable_monitoring: bool = Field(
        ...,
        alias="ENABLE_MONITORING",
    )

    # -------------------------------------------------------------------------
    # Evaluation
    # -------------------------------------------------------------------------

    enable_evaluation: bool = Field(
        ...,
        alias="ENABLE_EVALUATION",
    )

    # -------------------------------------------------------------------------
    # Debug / Monitoring
    # -------------------------------------------------------------------------

    enable_debug_mode: bool = Field(
        default=False,
        alias="ENABLE_DEBUG_MODE",
    )

    # -------------------------------------------------------------------------
    # Validators
    # -------------------------------------------------------------------------

    @field_validator("vector_weight")
    @classmethod
    def validate_vector_weight(cls, value: float):
        if not 0 <= value <= 1:
            raise ValueError(
                "VECTOR_WEIGHT must be between 0 and 1"
            )
        return value

    @field_validator("bm25_weight")
    @classmethod
    def validate_bm25_weight(cls, value: float):
        if not 0 <= value <= 1:
            raise ValueError(
                "BM25_WEIGHT must be between 0 and 1"
            )
        return value

    @field_validator("mmr_lambda")
    @classmethod
    def validate_mmr_lambda(cls, value: float):
        if not 0 <= value <= 1:
            raise ValueError(
                "MMR_LAMBDA must be between 0 and 1"
            )
        return value

    @model_validator(mode="after")
    def validate_hybrid_weights(self):
        total = round(
            self.vector_weight + self.bm25_weight,
            4,
        )

        if total != 1.0:
            raise ValueError(
                "VECTOR_WEIGHT + BM25_WEIGHT must equal 1.0"
            )

        return self

    @model_validator(mode="after")
    def validate_provider_requirements(self):

        if self.llm_provider == LLMProviderType.GROQ:
            if not self.groq_api_key:
                raise ValueError(
                    "GROQ_API_KEY is required when "
                    "LLM_PROVIDER=groq"
                )

        return self

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )