# ─────────────────────────────────────────────────────────────────────────────
# generation_metrics.py
#
# Responsibilities:
#   • Evaluate LLM output quality
# ─────────────────────────────────────────────────────────────────────────────


class GenerationMetrics:

    def faithfulness(self, answer, context):

        context_text = " ".join(context)

        return int(any(word in context_text for word in answer.split()))

    def citation_coverage(self, citations, expected_chunks):

        if not expected_chunks:
            return 0.0

        return len(set(citations) & set(expected_chunks)) / len(expected_chunks)

    def context_utilization(self, answer, context):

        used = sum(
            1 for chunk in context
            if any(word in answer for word in chunk.split())
        )

        return used / len(context) if context else 0