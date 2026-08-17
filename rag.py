"""
rag.py
------
A small, fully local Retrieval-Augmented "Generation" pipeline.

No external API keys, no network calls. Retrieval uses TF-IDF + cosine
similarity (scikit-learn) over the KNOWLEDGE_BASE chunks. "Generation" is
extractive: the most relevant chunks are stitched into a readable answer.

This keeps the app genuinely runnable end-to-end (`streamlit run app.py`)
without needing an LLM API key or a local Ollama server, while preserving
the same retrieve -> generate -> cite interface the original app expected.

Swap `generate_answer` internals for a real LLM call (e.g. Ollama, Claude
API) later without touching app.py — the function signature stays the same.
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from knowledge_base import KNOWLEDGE_BASE

# ---------------------------------------------------------------------------
# Build the retrieval index once at import time (mirrors loading a vector DB)
# ---------------------------------------------------------------------------

_CORPUS = [doc["content"] for doc in KNOWLEDGE_BASE]

_VECTORIZER = TfidfVectorizer(stop_words="english")
_DOC_MATRIX = _VECTORIZER.fit_transform(_CORPUS)

TOP_K = 3
MIN_SIMILARITY = 0.05  # below this, we treat the query as "no good match"


def retrieve(question: str, top_k: int = TOP_K):
    """Return the top_k most relevant knowledge-base chunks for a question."""
    query_vec = _VECTORIZER.transform([question])
    scores = cosine_similarity(query_vec, _DOC_MATRIX).flatten()

    ranked_indices = scores.argsort()[::-1][:top_k]

    results = []
    for idx in ranked_indices:
        if scores[idx] < MIN_SIMILARITY:
            continue
        doc = KNOWLEDGE_BASE[idx]
        results.append(
            {
                "id": doc["id"],
                "category": doc["category"],
                "source": doc["source"],
                "content": doc["content"],
                "score": float(scores[idx]),
            }
        )
    return results


def _compose_answer(question: str, retrieved: list) -> str:
    """Turn retrieved chunks into a readable, extractive answer."""
    if not retrieved:
        return (
            "I couldn't find anything in the knowledge base that directly "
            "answers that. Try rephrasing, or ask about academic rules, "
            "attendance, examinations, scholarships, or student services."
        )

    if len(retrieved) == 1:
        return retrieved[0]["content"]

    lines = ["Here's what I found relevant to your question:\n"]
    for doc in retrieved:
        lines.append(f"- **{doc['category']}**: {doc['content']}")
    return "\n".join(lines)


def generate_answer(question: str):
    """
    Main entry point used by the Streamlit app.

    Returns (answer: str, retrieved: list[dict]) exactly like the original
    interface, so app.py's `item["source"]` lookups keep working.
    """
    retrieved = retrieve(question)
    answer = _compose_answer(question, retrieved)
    return answer, retrieved
