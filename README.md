# Kooka

Your compliance is always being watched — in a good way.

An agentic AI compliance auditor for Australian businesses. Ingests
company documents, checks them against live Australian regulation using
a grounded RAG + multi-agent pipeline, and returns citation-backed
findings that update when the law changes.

## Status
Layer 1 — project foundation and development environment. Under active
construction.

## Setup (Windows)
\`\`\`powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
pre-commit install
\`\`\`