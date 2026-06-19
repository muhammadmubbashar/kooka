"""Tests for the ingestion layer."""

from ingestion.chunker import chunk_text
from ingestion.models import Chunk


def test_chunk_text_returns_chunks():
    text = "word " * 500  # ~2500 characters
    chunks = chunk_text(text, source="test.txt")
    assert len(chunks) > 1
    assert all(isinstance(c, Chunk) for c in chunks)


def test_chunks_have_correct_metadata():
    text = "word " * 500
    chunks = chunk_text(text, source="report.pdf")
    assert chunks[0].source == "report.pdf"
    assert chunks[0].chunk_index == 0
    assert chunks[1].chunk_index == 1


def test_chunks_overlap():
    text = "abcdefghij" * 100  # 1000 chars, no spaces to normalise away
    chunks = chunk_text(text, source="t.txt", chunk_size=400, chunk_overlap=100)
    # The end of chunk 0 should reappear at the start of chunk 1.
    tail_of_first = chunks[0].text[-100:]
    head_of_second = chunks[1].text[:100]
    assert tail_of_first == head_of_second


def test_empty_text_returns_no_chunks():
    assert chunk_text("", source="empty.txt") == []


def test_overlap_larger_than_size_raises():
    import pytest

    with pytest.raises(ValueError):
        chunk_text("some text", source="t.txt", chunk_size=100, chunk_overlap=100)
