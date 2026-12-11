---
name: Visa RAG Pipeline
description: Use for work on the Korean visa manual RAG pipeline (extract, chunk, embed, retrieve, chat) or its JSON data contracts
---

# Visa RAG Pipeline

Korean visa/stay manuals become a RAG chatbot. Each stage reads the previous
stage's JSON from `data/processed/` and writes its own.

## Stages

| Stage | Script | Output | Status |
| --- | --- | --- | --- |
| Extract | `src/extract.py` | `pages.json` | done |
| Chunk | `src/chunk.py` | `chunks.json` | done |
| Embed | `src/embed.py` | `chroma_db/` | stub |
| Retrieve | `src/retrieve.py` | — | stub |
| Chat | `src/chat.py` | answers | stub |
| UI | `app/streamlit_app.py` | Streamlit page | stub |

Check the file before assuming a stage exists; several are empty.

## Data contracts

Page record: `document_id`, `document_title`, `version`, `page` (1-based),
`text`.

Chunk record: `chunk_id` (`{document_id}_{page}_{chunk_index}`),
`document_id`, `document_title`, `version`, `page`, `chunk_index`, `text`.

Chunking uses the `cl100k_base` tokenizer with 700-token chunks and 100-token
overlap. Keep both artefacts' fields stable: retrieval and citation code will
depend on them.

## Workflow

1. Run from the repo root with the venv active.
2. Run stages in order and check the counts each one prints.
3. Verify with the diagnostics before moving on:

   ```sh
   python src/check_extraction.py      # text length per document, short pages
   python src/check_chunks.py          # chunk counts and token distribution
   python src/check_short_chunks.py    # chunks under 30 tokens
   python src/inspect_pages.py         # render flagged pages to PNG
   ```

4. Report page/chunk counts and anything suspicious instead of silently
   accepting a big drop between stages.

## Rules

- `data/raw/`, `data/processed/`, and `chroma_db/` are git-ignored. Never
  commit artefacts; regenerate them.
- Korean text: always `encoding="utf-8"` and `ensure_ascii=False`.
- Preserve source metadata on every downstream record so answers can cite
  document, version, and page.
- Page numbers are 1-based everywhere, including `chunk_id` and PNG names.
- Short or empty pages are a known data issue (scanned pages, figures, tables).
  Inspect the PNGs instead of dropping the content by assumption.
- Do not renumber or reorder pages to hide an extraction gap.

## Environment

Python 3.13 in `.venv`; dependencies are pinned in `requirements.txt`. See the
`python-development` skill for style and testing conventions.
