# ─────────────────────────────────────────────────────────────────────────────
# rag_generator.py
#
# Responsibilities:
#   • Orchestrate full RAG pipeline
#   • Combine retrieval + prompt + LLM
#   • Return structured response
# ─────────────────────────────────────────────────────────────────────────────


from generation.prompt.rag_prompt_template import RAG_PROMPT
from generation.context.context_builder import ContextBuilder
from generation.llm.llm_service import LLMService
from generation.citations.citation_builder import CitationBuilder


class RAGGenerator:

    def __init__(self, db_session):

        self.context_builder = ContextBuilder(db_session)
        self.llm = LLMService()
        self.citation = CitationBuilder()

    def generate(self, query: str, retrieved_chunks: list[dict]):

        context = self.context_builder.build(
            retrieved_chunks
        )

        prompt = RAG_PROMPT.format(
            context=context,
            question=query
        )

        raw_output = self.llm.generate(prompt)

        citations = self.citation.extract(raw_output)

        return {
            "answer": raw_output,
            "citations": citations
        }