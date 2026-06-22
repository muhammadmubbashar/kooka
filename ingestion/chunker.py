"""Fixed-size text chunking with overlap.

Splits a document's raw text into overlapping, fixed-size pieces. Overlap
preserves ideas that fall on chunk boundaries. This is the standard
production starting point; semantic chunking is a later refinement.
"""

from ingestion.models import Chunk

# Defaults chosen as a sensible middle ground. Tunable later / via config.
DEFAULT_CHUNK_SIZE = 800  # characters per chunk (~150-200 tokens)
DEFAULT_CHUNK_OVERLAP = 150  # characters shared between neighbours


def chunk_text(
    text: str,
    source: str,
    chunk_size: int = DEFAULT_CHUNK_SIZE,
    chunk_overlap: int = DEFAULT_CHUNK_OVERLAP,
) -> list[Chunk]:
    """Split text into overlapping fixed-size chunks.

    Args:
        text: The full document text to split.
        source: Identifier of the source document (for traceability).
        chunk_size: Target size of each chunk, in characters.
        chunk_overlap: Number of characters each chunk shares with the
            previous one, to preserve boundary-spanning ideas.

    Returns:
        A list of Chunk objects in document order.
    """
    if chunk_overlap >= chunk_size:
        raise ValueError("chunk_overlap must be smaller than chunk_size")

    # Normalise whitespace so chunk boundaries aren't thrown off by
    # stray newlines or runs of spaces from the parser.
    cleaned = " ".join(text.split())

    if not cleaned:
        return []

    chunks: list[Chunk] = []
    start = 0
    index = 0

    # The "stride" is how far we advance the window each step. Because it
    # is smaller than chunk_size, consecutive windows overlap.
    stride = chunk_size - chunk_overlap

    while start < len(cleaned):
        end = start + chunk_size
        piece = cleaned[start:end]

        chunks.append(Chunk(text=piece, source=source, chunk_index=index))

        index += 1
        start += stride

    return chunks
