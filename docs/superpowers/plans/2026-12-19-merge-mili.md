# Merge mili into folhas Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** One `folhas` command with `grid` and `sheet` subcommands on a current Python toolchain.

**Architecture:** A single `folhas` package. `cli.py` parses arguments with argparse and calls
`grid.render` or `sheet.render`, each of which draws one PDF page with reportlab.

**Tech Stack:** Python 3.14, uv, reportlab, prettyconf, gettext, pytest, pypdf (tests), ruff, ty, pre-commit.

**Spec:** `docs/superpowers/specs/2026-12-19-merge-mili-design.md`

## Global Constraints

- No module does work at import that can raise (no font registration, no file access).
- Environment names: `FOLHAS_NAME`, `FOLHAS_COURSE`, `FOLHAS_STUDENT_ID`; each defaults to `""`.
- Source strings are English; `pt_BR` catalog ships compiled.
- Nothing under `~/Work/mili` is touched. No existing file is deleted.
- Tests are functions, no `mock.patch`.

## Review Focus

- Running from another directory: font and locale must resolve from the package, not the cwd.
- Missing `.env` and unset variables: `sheet` still renders, with empty fields.
- Missing subcommand or output path: argparse usage error, exit code 2.
- Output path in a directory that does not exist: the `OSError` surfaces, no partial handling.
- Non-ASCII title (`--title "Projeção"`): renders without error.

---

### Task 1: Project skeleton and `grid`

**Files:**
- Create: `pyproject.toml`, `Makefile`, `.gitignore`, `.python-version`, `folhas/__init__.py`,
  `folhas/grid.py`, `folhas/cli.py`, `tests/test_cli.py`
- Move: `folhas/pyproject.toml` and `folhas/.python-version` are superseded by the root files
  (left in place, ignored)

**Interfaces:**
- Produces: `folhas.grid.render(filename)`, `folhas.cli.main(argv=None)`, console script `folhas`.

- [ ] Write `test_grid_writes_a4_page(tmp_path)`: `main(["grid", str(path)])`, one page,
      mediabox 595.28 x 841.89 (±0.01).
- [ ] Write `test_missing_command_exits_2()`: `main([])` raises `SystemExit` with code 2.
- [ ] Run, see both fail.
- [ ] Implement `grid.render` from `~/Work/mili/mili.py` unchanged in drawing.
- [ ] Implement `cli.main` with a required argparse subparser.
- [ ] `make test` passes. Commit.

### Task 2: `sheet` with settings, fonts and gettext

**Files:**
- Move: `folhas/main.py` → `folhas/sheet.py`; `folhas/tgl-*.ttf` → `folhas/fonts/`
- Create: `folhas/settings.py`, `folhas/locale/pt_BR/LC_MESSAGES/folhas.po` and `.mo`, `.env.example`
- Modify: `folhas/cli.py`, `tests/test_cli.py`, `Makefile` (`make messages` compiles the catalog)

**Interfaces:**
- Consumes: `cli.main`.
- Produces: `folhas.sheet.render(filename, title="", sheet="", scale="")`.

- [ ] Write `test_sheet_writes_a4_landscape_page(tmp_path)`: mediabox 841.89 x 595.28.
- [ ] Write `test_sheet_draws_title_and_student_fields(tmp_path, monkeypatch)`: set the three
      variables and `LANGUAGE=pt_BR`, run from `tmp_path` as cwd with `--title "Projeção"
      --sheet 1/3 --scale 1:2`; extracted text contains `PROJEÇÃO`, `1/3`, `1:2`, the name and `RA:`.
- [ ] Run, see both fail.
- [ ] Implement: `settings.py` reads the variables on call; `sheet.render` registers the font
      from `Path(__file__).parent / "fonts"` and translates labels through gettext with
      `localedir` inside the package.
- [ ] `make test` passes. Commit.

### Task 3: Tooling and README

**Files:**
- Create: `.pre-commit-config.yaml`, `README.md`

- [ ] `make lint`, `make format`, `make typecheck` pass.
- [ ] README covers setup, usage, `.env`, tests.
- [ ] Commit.
