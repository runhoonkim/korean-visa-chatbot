# AGENTS.md

Korean visa/stay manual RAG chatbot. PDFs are extracted to JSON, chunked by
token count, then embedded and retrieved for a chat interface.

## Layout

```text
app/streamlit_app.py     Streamlit UI (stub)
src/extract.py           PDF -> data/processed/pages.json
src/chunk.py             pages.json -> data/processed/chunks.json
src/embed.py             chunks.json -> chroma_db/ (stub)
src/retrieve.py          similarity search (stub)
src/chat.py              answer generation (stub)
src/main.py              pipeline entry point (stub)
src/check_extraction.py  Text-length report on pages.json
src/check_chunks.py      Chunk counts and token statistics
src/check_short_chunks.py  Lists chunks under 30 tokens
src/inspect_pages.py     Renders flagged PDF pages to PNG in
                         data/processed/qa_pages/
data/raw/                Source PDFs (git-ignored)
data/processed/          Generated JSON and QA images (git-ignored)
chroma_db/               Generated vector store (git-ignored)
tests/                   pytest suite (currently empty)
```

Extract and chunk are implemented; embed, retrieve, chat, the Streamlit UI,
and `main.py` are stubs. Check a file before assuming its stage exists.

## Documents

`src/extract.py` defines the source set in `DOCUMENTS`:

| id | title | version |
| --- | --- | --- |
| `visa_issuance` | 사증발급 안내 매뉴얼 | 2026-09 |
| `visa_stay` | 외국인체류 안내 매뉴얼 | 2026-09 |
| `visa_revisions` | 사증·체류업무 매뉴얼 수정 이력 | 2026-09-18 |

Page records carry `document_id`, `document_title`, `version`, 1-based `page`,
and `text`. Chunk records add `chunk_id`
(`{document_id}_{page}_{chunk_index}`) and `chunk_index`. Chunking uses the
`cl100k_base` tokenizer with 700-token chunks and 100-token overlap.

Pages with little text are usually scanned pages or tables; `inspect_pages.py`
saves them under `data/processed/qa_pages/` for visual review.

## Commands

```sh
source .venv/bin/activate
python src/extract.py            # regenerate data/processed/pages.json
python src/chunk.py              # regenerate data/processed/chunks.json
python src/check_extraction.py   # per-document text stats, short pages
python src/check_chunks.py       # chunk counts and token distribution
python src/check_short_chunks.py # chunks under 30 tokens
python src/inspect_pages.py      # render flagged pages to PNG
pytest                           # tests/ is currently empty
streamlit run app/streamlit_app.py
```

## Conventions

- Python 3.13, standard library plus the pinned deps in `requirements.txt`.
  Use `pathlib.Path` for paths and `with` blocks for file handles.
- Text is Korean: always read/write JSON with `encoding="utf-8"` and
  `ensure_ascii=False`.
- Keep generated artifacts out of git (`data/raw/`, `data/processed/`,
  `chroma_db/`, `.venv/`). Never hand-edit generated JSON.
- Prefer small functions with docstrings; extraction and chunking return data
  rather than printing it, and `main()` does the I/O and summary.
- Commit messages: short imperative lowercase subject, body only when needed.
  Commit specific paths, never `git add -A`. Do not push unless asked.

## Skills and agents

- Skill `commit` (`@commit`): stages named files and writes the commit.
- Skill `visa-rag`: pipeline stages, JSON data contracts, and QA commands.
- Skill `python-development`: environment, dependencies, script layout, style.
- Subagent `reviewer`: read-only pre-commit review of the staged diff, run it
  as "use the reviewer subagent" before committing risky changes.
