"""Data models for the ingestion layer.

A Chunk is the fundamental unit produced by ingestion: a piece of
document text plus the metadata needed to trace it back to its source.
Every downstream layer (embedding, retrieval, citation) depends on this
shape, so it is defined once, here, as the contract.
"""

from pydantic import BaseModel, Field


class Chunk(BaseModel):
    """One searchable piece of a document.

    Carries the text itself plus enough metadata to (a) embed it,
    (b) retrieve it, and (c) cite it back to its origin — which is
    essential for a compliance tool that must justify every finding.
    """

    text: str = Field(..., description="The chunk's text content.")
    source: str = Field(
        ..., description="Filename or identifier of the source document."
    )
    chunk_index: int = Field(
        ..., description="Position of this chunk within the document (0-based)."
    )

    def __repr__(self) -> str:
        preview = self.text[:50].replace("\n", " ")
        return f"Chunk(source={self.source!r}, index={self.chunk_index}, text={preview!r}...)"
