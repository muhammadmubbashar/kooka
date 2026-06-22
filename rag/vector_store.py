"""Vector store: persist chunk embeddings and search them by similarity.

Wraps a local Qdrant instance. Each chunk is stored as a "point" — a
vector plus a payload carrying the chunk's text and source metadata, so
search results can be shown and cited. Uses cosine similarity.
"""

import uuid

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, PointStruct, VectorParams

from ingestion.models import Chunk
from rag.embedder import embed_texts

COLLECTION_NAME = "documents"
VECTOR_SIZE = 384  # must match the embedding model's output dimension
STORAGE_PATH = "./qdrant_data"  # on-disk persistence


class VectorStore:
    """A thin wrapper around Qdrant for storing and searching chunks."""

    def __init__(self) -> None:
        self.client = QdrantClient(path=STORAGE_PATH)
        self._ensure_collection()

    def _ensure_collection(self) -> None:
        """Create the collection if it doesn't already exist (idempotent)."""
        existing = [c.name for c in self.client.get_collections().collections]
        if COLLECTION_NAME not in existing:
            self.client.create_collection(
                collection_name=COLLECTION_NAME,
                vectors_config=VectorParams(
                    size=VECTOR_SIZE,
                    distance=Distance.COSINE,
                ),
            )

    def add_chunks(self, chunks: list[Chunk]) -> None:
        """Embed and store a list of chunks as points (vector + payload)."""
        if not chunks:
            return

        texts = [chunk.text for chunk in chunks]
        vectors = embed_texts(texts)

        points = [
            PointStruct(
                id=str(uuid.uuid4()),
                vector=vector,
                payload={
                    "text": chunk.text,
                    "source": chunk.source,
                    "chunk_index": chunk.chunk_index,
                },
            )
            for chunk, vector in zip(chunks, vectors)
        ]

        self.client.upsert(collection_name=COLLECTION_NAME, points=points)

    def search(self, query: str, top_k: int = 3) -> list[dict]:
        """Find the chunks most semantically similar to a query.

        The query is embedded with the SAME model as the documents, so
        the vectors are comparable. Returns the top_k nearest chunks with
        their text, source, and similarity score.
        """
        query_vector = embed_texts([query])[0]

        response = self.client.query_points(
            collection_name=COLLECTION_NAME,
            query=query_vector,
            limit=top_k,
        )

        return [
            {
                "text": hit.payload["text"],
                "source": hit.payload["source"],
                "score": hit.score,
            }
            for hit in response.points
        ]
