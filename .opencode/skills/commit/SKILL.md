---
name: Conventional Commit
description: Commit specific project files with a reviewed, repo-matched commit message
---

## Workflow

1. Inspect the repository before writing anything:
   - `git status --short`
   - `git log -5 --format=%s`
   - `git diff --cached`
   - `git diff -- <paths>` for any target file that is not staged yet
2. Read the full diff of the target files and describe the intent of the
   change, not just the mechanics (rename vs. refactor vs. new behavior).
3. Match the existing repo style: short imperative lowercase subjects, no
   conventional-commit prefixes, and no footers unless the change needs them.
4. Draft a subject of 72 characters or fewer in imperative mood ("Add ...",
   "Refactor ...", not "Added ..." or "Adds ..."). Add a body with short
   bullets only when the diff contains several distinct changes.
5. Ask before committing when a change is ambiguous, unexpected, or looks like
   leftover debugging code.
6. Stage explicitly by path: `git add <path> ...`. Never use `git add -A`,
   `git add .`, or `git commit -a`.
7. Commit with a heredoc so formatting survives the shell:

   ```sh
   git commit -F - <<'EOF'
   Subject line

   Optional body.
   EOF
   ```

8. Verify the result with `git log -1 --stat` and `git status -sb`, then report
   the short hash, branch, and ahead/behind count against the upstream.
9. Never push unless the user explicitly asks.

## Guardrails

- Commit only the paths the user named. If pre-staged or unrelated changes are
  present, leave them staged and say so.
- Never commit `.env`, secrets, `.venv/`, `__pycache__/`, `chroma_db/`,
  `data/raw/`, or `data/processed/`; these are git-ignored for a reason.
- Never amend, rebase, reset, or force push unless explicitly asked.
- If a file lacks a trailing newline, report it instead of silently
  reformatting unrelated lines.
- Do not invent test results or verification steps that were not run.
