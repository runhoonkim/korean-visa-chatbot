# AGENTS.md

Korean visa/stay manual RAG chatbot. PDFs are extracted to JSON, then chunked,
embedded, and retrieved for a chat interface.

## Layout

```text
app/streamlit_app.py   Streamlit UI (stub, not implemented yet)
src/extract.py         PDF -> data/processed/pages.json (implemented)
src/check_extraction.py  Ad-hoc pandas sanity report on pages.json (untracked)
src/chunk.py           chunking (stub)
src/embed.py           embedding into Chroma (stub)
src/retrieve.py        retrieval (stub)
src/chat.py            answer generation (stub)
src/main.py            pipeline entry point (stub)
data/raw/              source PDFs (git-ignored)
data/processed/        generated JSON (git-ignored)
chroma_db/             generated vector store (git-ignored)
```

Only `src/extract.py` currently has logic. Do not assume the rest of the
pipeline exists; check the file before describing or calling it.

## Documents

`src/extract.py` defines the source set in `DOCUMENTS`:

| id | title | version |
| --- | --- | --- |
| `visa_issuance` | 사증발급 안내 매뉴얼 | 2026-09 |
| `visa_stay` | 외국인체류 안내 매뉴얼 | 2026-09 |
| `visa_revisions` | 사증·체류업무 매뉴얼 수정 이력 | 2026-09-18 |

Each page record has `document_id`, `document_title`, `version`, 1-based
`page`, and `text`.

## Commands

```sh
source .venv/bin/activate
python src/extract.py          # regenerate data/processed/pages.json
python src/check_extraction.py # print per-document page/text stats
pytest                         # tests/ is currently empty
streamlit run app/streamlit_app.py
```

## Conventions

- Python 3, standard library plus the pinned deps in `requirements.txt`.
  Use `pathlib.Path` for paths and `with` blocks for file handles.
- Text is Korean: always read/write JSON with `encoding="utf-8"` and
  `ensure_ascii=False`.
- Keep generated artifacts out of git (`data/raw/`, `data/processed/`,
  `chroma_db/`, `.venv/`).
- Prefer small functions with docstrings; extraction returns data rather than
  printing it.
- Commit messages: short imperative lowercase subject, body only when needed.
  Commit specific paths, never `git add -A`. Do not push unless asked.

## Skills and agents

- `/` skill `commit` (`@commit`): stages named files and writes the commit.
- Subagent `reviewer`: read-only pre-commit review of the staged diff, run it
  as "use the reviewer subagent" before committing risky changes.
