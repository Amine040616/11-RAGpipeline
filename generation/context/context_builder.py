# ─────────────────────────────────────────────────────────────────────────────
# context_builder.py
#
# Responsibilities:
#   • Convert retrieved chunks into LLM-ready context
#   • Attach chunk metadata for citations
# ─────────────────────────────────────────────────────────────────────────────


from repositories.chunk_repository import ChunkRepository


class ContextBuilder:

    def __init__(self, db_session):
        self.repo = ChunkRepository(db_session)

    def build(self, retrieved_results: list[dict]) -> str:

        context_blocks = []

        for item in retrieved_results:

            chunk = self.repo.get_by_embedding_id(
                item["chunk_id"]
            )

            if not chunk:
                continue

            block = f"""
[chunk_id: {chunk.embedding_id}]
[document_id: {chunk.document_id}]
[source: {chunk.source}]

{chunk.content}
"""

            context_blocks.append(block)

        return "\n\n".join(context_blocks)