# Cited RAG Assistant

Local Python RAG pipeline using rank-bm25 and pypdf with source/page citations, abstention on out-of-scope questions, single-query and interactive CLI modes, and pass-rate evaluation.

## Project Structure
- src/ingest.py - chunks raw documents into data/processed/chunks.json with source and page metadata
- src/retrieve.py - BM25 retrieval over processed chunks
- src/ask.py - answers questions with citations or abstains (CLI and interactive mode)
- src/eval.py - runs eval/qa_set.json and reports pass rate

## Usage
python src/ingest.py
python src/ask.py
python src/eval.py
