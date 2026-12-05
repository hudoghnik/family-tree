# Family tree (familytree)

Free **desktop** app for building and **printing** a genealogy chart. **Offline**, no account. All features are free; donations (Boosty/Telegram) unlock nothing. Family data is not sent to ads or used to train AI.

**Author:** Stas — developed with AI tools (see “About” in future builds), including Grok and Cursor on this repository.

## Focus

**Predictable print** is the main differentiator: poster PDF at exact physical sizes (A1–A4) and a multipage A4 kit for home assembly (overlap, marks, assembly map, no card cut at seams, skip empty sheets — see `docs/SPEC_print_prototype.md`).

## Current status (early)

| Stage | Scope | Status |
|-------|--------|--------|
| 0 | Specification, repository skeleton, fictional test data | **now** |
| 1 | Print prototype (GEDCOM → PDF, no GUI) | next |
| 2–6 | Storage, editor, styles, installer, beta | see `docs/ROADMAP.md` |

There is no full application yet: GEDCOM import is a growing stub, layout and PDF export are not implemented (Stage 1).

## Stack (planned)

Python 3.12+, SQLite, PySide6 (GUI later), PDF library TBD after prototype, Pillow, PyInstaller.

## Development

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -e ".[dev]"
pytest -q
ruff check src tests
```

Fictional test tree: `tests/data/family38/` (GEDCOM + placeholder photos).

## Docs

- `docs/SPEC_print_prototype.md` — Stage 1 print requirements
- `docs/DATA_MODEL.md`, `docs/DECISIONS.md`, `docs/ROADMAP.md`
- `AGENTS.md` — rules for AI assistants in this repo

## License

Source code: **GNU GPL v3 or any later version** (GPL-3.0-or-later). See [`LICENSE`](LICENSE).