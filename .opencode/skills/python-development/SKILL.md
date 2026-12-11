---
name: Python Development
description: Use when writing, refactoring, testing, or reviewing Python code in this repo (venv, dependencies, style, script layout)
---

# Python Development

Conventions for Python work in this project. `AGENTS.md` has the project-wide
rules; this skill covers how to write code that fits.

## Environment

- Python 3.13 in `.venv` (`.venv/bin/python`, `.venv/bin/pytest`).
- Dependencies are pinned in `requirements.txt`. Do not add a package without
  agreeing on it first, and keep the pin style consistent when you do.
- Activate with `source .venv/bin/activate`; commands below assume that.

## Commands

```sh
python src/<stage>.py           # run a pipeline stage
python src/check_<thing>.py     # run an ad-hoc data check
python -m py_compile src/*.py   # cheap syntax check before committing
pytest                          # tests/ is currently empty
```

## Script layout

Pipeline scripts are modules with a `main()` and an `if __name__ ==
"__main__"` guard, so they can be imported and tested:

1. Module docstring: what it does, what it reads and writes, and a `Usage:`
   line with the exact command.
2. `Path` constants for input/output at module level, e.g.
   `INPUT_PATH = Path("data/processed/pages.json")`.
3. Small functions that return data and do not print; `main()` does the I/O
   and the summary output.
4. Docstring on every non-trivial function with `Args:` / `Returns:`.
5. End the file with a newline.

Existing examples: `src/extract.py`, `src/chunk.py`.

## Style

- Standard library plus pinned deps; `pathlib.Path` for paths, `with` for
  file handles.
- Always `encoding="utf-8"` and `ensure_ascii=False` for JSON. Korean text is
  the default case here, not an edge case.
- Four-space indent, blank line between top-level definitions, keep the
  existing short-line style. No formatter or linter is configured, so match
  the surrounding code rather than reformatting it.
- Prefer clear loops and comments over clever one-liners; comment *why* (sort
  order, 1-based pages, tokenizer choice), not *what*.
- Avoid `__import__` tricks in new code; import normally at the top.

## Testing

- `tests/` is empty. Add pytest tests beside new logic, especially for pure
  functions like `split_text()`; use small fixed inputs, no network calls.
- `src/check_*.py` are manual diagnostics, not tests. Do not count them as
  verification in a commit message.

## Guardrails

- Never commit `data/`, `chroma_db/`, `.venv/`, `__pycache__/`, or `.env`.
- Do not hand-edit generated JSON (`pages.json`, `chunks.json`); fix the stage
  that produced it and regenerate.
- Read `AGENTS.md` before changing pipeline behaviour or commit conventions.
