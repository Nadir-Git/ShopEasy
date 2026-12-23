"""Loads the FAISS index and chunks, and searches them."""
import json

import faiss
from sentence_transformers import SentenceTransformer

import config


class Retriever:
    def __init__(self):
        self.index = faiss.read_index(str(config.INDEX_PATH))
        self.chunks = json.loads(config.CHUNKS_PATH.read_text(encoding="utf-8"))
        if self.index.ntotal != len(self.chunks):
            raise ValueError("index.faiss and chunks.json do not match. Rebuild both together.")
        self.model = SentenceTransformer(config.EMBEDDING_MODEL)

    def search(self, question):
        """Return the most relevant chunks, or an empty list if none is close enough."""
        vector = self.model.encode(
            [question], normalize_embeddings=True, convert_to_numpy=True
        ).astype("float32")
        scores, ids = self.index.search(vector, min(config.TOP_K, len(self.chunks)))
        return [
            {**self.chunks[i], "score": float(score)}
            for score, i in zip(scores[0], ids[0])
            if i >= 0 and score >= config.MIN_SCORE
        ]
