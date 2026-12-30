import faiss
from chunking import chunk_text

class KnowledgeBase:
    """Chunks ko embeddings mein badal kar FAISS mein store aur search karta hai."""

    def __init__(self, embedder):
        self.embedder = embedder
        self.chunks, self.index, self.names = [], None, []

    @property
    def ready(self):
        return self.index is not None and len(self.chunks) > 0

    def build(self, chunks, names):
        texts = [c["text"] for c in chunks]
        emb = self.embedder.encode(texts, normalize_embeddings=True, convert_to_numpy=True,
                                   batch_size=32, show_progress_bar=False).astype("float32")
        index = faiss.IndexFlatIP(emb.shape[1])   # normalized vectors par inner product = cosine similarity
        index.add(emb)
        self.chunks, self.index, self.names = chunks, index, names

    def search(self, query, k=4):
        if not self.ready:
            return []
        qv = self.embedder.encode([query], normalize_embeddings=True, convert_to_numpy=True).astype("float32")
        scores, ids = self.index.search(qv, min(k, len(self.chunks)))
        return [{"text": self.chunks[i]["text"], "source": self.chunks[i]["source"], "score": float(s)}
                for s, i in zip(scores[0], ids[0]) if i != -1]


if __name__ == "__main__":
    import sys
    from sentence_transformers import SentenceTransformer

    model = SentenceTransformer(sys.argv[1], local_files_only=True)
    kb = KnowledgeBase(model)
    text = "1. Shipping\nDelivery takes five working days.\n2. Refunds\nKeep your receipt."
    kb.build([{"source": "example", "text": t} for t in chunk_text(text)], ["example"])
    print(kb.search("How long will my order take?", k=1))
