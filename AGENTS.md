# AGENTS.md — guide for AI coding assistants

This repository builds a **free, offline, Windows-first desktop family-tree app** with **predictable print output**. Multiple assistants (ChatGPT/Codex, Claude, Cursor agents) may work here in turns — follow this file and keep **tests as the source of truth**.

## Product goals

- Desktop app, offline, no account; all features free; voluntary donations unlock nothing.
- Family data never sent to ads or used to train AI. User-facing copy in **Russian**; code and comments in **English**.
- Core differentiator: **print** — poster PDF at exact physical size; home-assembly multipage A4 kit with overlap, marks, assembly map, no card cut at seams, skip truly empty sheets, vector text/lines, Cyrillic fonts, photo quality from originals, conflict UI when constraints clash.
- Data: graph model (persons, unions, parent-child types, events, media, sources, layout settings). Tree layout is derived. GEDCOM 5.5.1 import/export first.
- About screen: app made by Stas with AI tools.

## Stack

- Python **3.12+**
- GUI (later): **PySide6**
- Storage: **SQLite**
- PDF: chosen after prototype (ReportLab vs PyMuPDF — Cyrillic, large pages, image quality)
- Images: **Pillow**
- Packaging (later): **PyInstaller**
- Dev: **pytest**, **ruff**, type hints

## Repository layout

```
src/familytree/          # application package
  gedcom/                # GEDCOM import (growing)
tests/
  data/family38/         # fictional GEDCOM + photos (38 persons) — safe to commit
docs/
  SPEC_print_prototype.md
  DATA_MODEL.md
  DECISIONS.md
  ROADMAP.md
  research/              # problem statements (e.g. print comparison PDF)
```

## Coding conventions

1. **Type hints** on public functions and dataclasses.
2. **Ruff** for lint/format policy (`pyproject.toml`); CI runs `ruff check`.
3. **pytest** for behavior; add/update tests when changing parsing, layout rules, or export.
4. **Small PRs** — one logical change; update docs when behavior or decisions change.
5. Record non-trivial choices in **`docs/DECISIONS.md`** (date + decision + rationale).
6. **Never commit** real family GEDCOM, personal photos, or private SQLite databases.

## Clean-room rule

Do **not** copy code, assets, texts, icons, or recognizable UI from other genealogy apps (Gramps, Ancestris, MyHeritage, «Древо Жизни», etc.). Observations of their **output** are allowed only as written problem descriptions (see `docs/research/`).

Open-source libraries are fine after a **license check**.

## Tests are the source of truth

If a spec doc and a test disagree, fix the mismatch explicitly: either update the spec or the code, never leave silent drift.

Fixture `tests/data/family38/family.ged`: 38 persons, 14 families, adoption (`@I30@`), remarriage (`@I7@` → `@F5@` + `@F6@`), maiden names, UTF-8 Cyrillic.

## Stage boundaries

- **Stage 0 (now):** skeleton, docs, GEDCOM stub, CI.
- **Stage 1:** print prototype — **no full GUI**; layout engine + PDF per `docs/SPEC_print_prototype.md`.
- Do not implement layout/PDF until Stage 1 work is explicitly scoped in a task.

## Commands

```bash
pip install -e ".[dev]"
pytest -q
ruff check src tests
```

## License

Project license: **GPL-3.0-or-later** (`LICENSE`). Planned dependencies vs GPL — see `docs/DECISIONS.md`.
