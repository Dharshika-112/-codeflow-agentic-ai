"""
RAG Embedder using Gemini text-embedding-004 (free tier).
Builds a FAISS index from the knowledge base on first use.
"""
import os
import numpy as np
from google import genai

class Embedder:
    def __init__(self):
        self._client = None
        self.index = None
        self.documents = []
        self._model = "models/gemini-embedding-001"

    def _get_client(self):
        if self._client is None:
            self._client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        return self._client

    def _embed_texts(self, texts: list[str]) -> np.ndarray:
        client = self._get_client()
        vectors = []
        for text in texts:
            result = client.models.embed_content(
                model=self._model,
                contents=text
            )
            vectors.append(result.embeddings[0].values)
        return np.array(vectors, dtype="float32")

    def create_index(self, documents: list[dict]):
        import faiss
        self.documents = documents
        texts = [doc["text"] for doc in documents]
        print(f"[RAG] Building FAISS index for {len(texts)} documents...")
        vectors = self._embed_texts(texts)
        dimension = vectors.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(vectors)
        print(f"[RAG] Index ready. Dimension={dimension}")

    def search(self, query: str, k: int = 3) -> list[dict]:
        if self.index is None or not self.documents:
            return []
        import faiss
        query_vec = self._embed_texts([query])
        distances, indices = self.index.search(query_vec, k)
        results = []
        for i in indices[0]:
            if 0 <= i < len(self.documents):
                results.append(self.documents[i])
        return results
