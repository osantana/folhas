# Merge mili into folhas

## Intent

`mili` (5 mm grid paper) and `folhas` (technical drawing sheet with title block) are two tiny
reportlab scripts that do the same kind of job. Keep one project, `folhas`, on a current Python
toolchain. The work continues mili's history and its GitHub repository, renamed to `folhas`.
The repository is public, so personal data stays out of the code.

## Goals

- One command with two subcommands:
  - `folhas grid OUTPUT.pdf`
  - `folhas sheet OUTPUT.pdf [--title T] [--sheet N/M] [--scale A:B]`
- Output of both stays visually identical to the old scripts when no option is given.
- Name, course and student ID come from the environment (`FOLHAS_NAME`, `FOLHAS_COURSE`,
  `FOLHAS_STUDENT_ID`) or a `.env` file, read with `prettyconf`.
- Title block labels are English in code and translated to `pt_BR` with gettext.
- Font is loaded from the package directory, at render time, never at import.
- `uv`, Python 3.14, `ruff`, `ty`, `pytest`, `pre-commit`, `Makefile`, `README.md`.

## Non-goals

- New paper sizes, new layouts, publishing to PyPI.
- Touching the `~/Work/mili` checkout.

## Approaches

1. **One package, argparse subcommands (picked).** Smallest thing that merges both scripts.
2. Two separate console scripts in one package. Rejected: no shared entry point, nothing gained.
3. A CLI framework (click/typer). Rejected: a dependency for two subcommands.

## Layout

```
pyproject.toml  Makefile  README.md  .pre-commit-config.yaml  .env.example
folhas/__init__.py  cli.py  grid.py  sheet.py  settings.py
folhas/fonts/tgl-*.ttf
folhas/locale/pt_BR/LC_MESSAGES/folhas.po (+ compiled .mo)
tests/test_cli.py
```

## Left to the builder

- Old leftovers inside `folhas/` (`.idea/`, `.venv/`, `poetry.lock`, `test.pdf`, `.DS_Store`)
  are ignored by git and not deleted; the owner decides.
- All four fonts are kept; only the regular one is used.
