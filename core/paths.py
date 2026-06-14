# ─────────────────────────────────────────────────────────────────────────────
# paths.py
#
# Responsibilities:
#   • Centralize filesystem paths
#   • Create required directories
#   • Support storage bootstrap
# ─────────────────────────────────────────────────────────────────────────────

from pathlib import Path

from config.manager import config_manager


class PathManager:
    """
    Centralized path manager.
    """

    def __init__(self):

        settings = config_manager.settings

        self.BASE_DIR = Path.cwd()

        self.DOCUMENTS_DIR = Path(
            settings.documents_dir
        )

        self.CHUNKS_DIR = Path(
            settings.chunks_dir
        )

        self.EMBEDDINGS_DIR = Path(
            settings.embeddings_dir
        )

        self.FAISS_INDEX_DIR = Path(
            settings.faiss_index_dir
        )

        self.MAPPINGS_DIR = Path(
            settings.mappings_dir
        )

        self.CACHE_DIR = Path(
            settings.cache_dir
        )

        self.LOG_DIR = Path("logs")

        self.DATA_RAW = Path("data/raw")
        self.DATA_PROCESSED = Path("data/processed")
        self.DATA_EVAL = Path("data/evaluation")

    def ensure_directories(self):
        """
        Create required directories.
        """

        directories = [
            self.DOCUMENTS_DIR,
            self.CHUNKS_DIR,
            self.EMBEDDINGS_DIR,
            self.FAISS_INDEX_DIR,
            self.MAPPINGS_DIR,
            self.CACHE_DIR,
            self.LOG_DIR,
            self.DATA_RAW,
            self.DATA_PROCESSED,
            self.DATA_EVAL,
        ]

        for directory in directories:
            directory.mkdir(
                parents=True,
                exist_ok=True,
            )


path_manager = PathManager()