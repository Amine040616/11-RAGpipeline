class Chunker:

    def __init__(self, chunk_size=500, overlap=100):
        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk(self, text: str):

        if len(text) <= self.chunk_size:
            return [text]

        chunks = []
        start = 0

        while start < len(text):

            end = min(start + self.chunk_size, len(text))
            chunk = text[start:end]

            chunks.append(chunk)

            if end == len(text):
                break

            start = end - self.overlap

            if start < 0:
                start = 0

        # 🟡 IMPORTANT: remove duplicates
        chunks = list(dict.fromkeys(chunks))

        return chunks