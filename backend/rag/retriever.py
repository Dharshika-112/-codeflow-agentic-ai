"""
RAG Retriever — converts code + analysis into a query,
searches FAISS, returns relevant concept text for Gemini.
"""
from .embedder import Embedder
from .documents.sample_docs import DOCUMENTS

_embedder = None

def get_embedder() -> Embedder:
    global _embedder
    if _embedder is None:
        _embedder = Embedder()
        _embedder.create_index(DOCUMENTS)
    return _embedder

def retrieve_context(code: str, analysis: dict) -> str:
    """
    Build a semantic query from the code and analysis,
    search FAISS, return top-3 relevant concept snippets.
    """
    try:
        embedder = get_embedder()

        # Build a rich query from what we know about the code
        parts = []
        if analysis.get("functions"):
            parts.append(f"functions: {', '.join(analysis['functions'])}")
        if analysis.get("loops"):
            parts.append(f"loops: {', '.join(analysis['loops'][:2])}")
        if analysis.get("classes"):
            parts.append(f"classes: {', '.join(analysis['classes'])}")
        if analysis.get("has_recursion"):
            parts.append("recursion")
        if analysis.get("complexity"):
            parts.append(f"complexity {analysis['complexity']}")
        if analysis.get("nested_loop_depth", 0) >= 2:
            parts.append("nested loops")

        query = f"Explain this Python code: {code[:300]}\nConcepts: {', '.join(parts)}"

        docs = embedder.search(query, k=3)
        return "\n".join(f"- {doc['text']}" for doc in docs)

    except Exception as e:
        print(f"[RAG] retrieve_context failed: {e}")
        return ""
