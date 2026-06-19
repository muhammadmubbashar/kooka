"""Ingestion pipeline orchestrator.

Connects the stages: parse a file into text, then chunk that text into
Chunk objects. This is the single entry point the rest of the app calls
to ingest a document. It contains no parsing or chunking logic itself —
it only sequences the dedicated modules.
"""

from pathlib import Path

from ingestion.chunker import chunk_text
from ingestion.models import Chunk
from ingestion.parser import parse_document


def ingest_document(path: str | Path) -> list[Chunk]:
    """Run the full ingestion pipeline for one document.

    Args:
        path: Path to the document file (.txt, .pdf, or .docx).

    Returns:
        A list of Chunk objects ready for the embedding layer.
    """
    path = Path(path)

    raw_text = parse_document(path)
    chunks = chunk_text(raw_text, source=path.name)

    return chunks
