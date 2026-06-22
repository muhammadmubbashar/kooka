"""Embedding client: turn text into vectors using a local model.

Uses a sentence-transformers model running locally, so document text
never leaves the environment — important for a compliance tool handling
sensitive documents. The model is loaded once at import time and reused.
"""

from sentence_transformers import SentenceTransformer

# The embedding model: small, fast, 384-dimensional vectors — a solid
# RAG default. Created ONCE here and reused for every call, because
# loading the model into memory is expensive and shouldn't be repeated.
MODEL_NAME = "all-MiniLM-L6-v2"
_model = SentenceTransformer(MODEL_NAME)


def embed_texts(texts: list[str]) -> list[list[float]]:
    """Embed a list of texts into a list of vectors.

    Args:
        texts: The text strings to embed.

    Returns:
        A list of vectors (one per input text), each a list of 384 floats.
    """
    vectors = _model.encode(texts, convert_to_numpy=False)

    return [v.tolist() for v in vectors]
