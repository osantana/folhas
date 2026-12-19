# folhas

Generate printable PDF sheets.

- `folhas grid`: A4 page with a 5 mm grid (formerly `mili.py`).
- `folhas sheet`: A4 landscape technical drawing sheet with a title block.

## Setup

Requires [uv](https://docs.astral.sh/uv/) and, to rebuild translations, GNU gettext.

```bash
uv sync
uv run pre-commit install
cp .env.example .env
```

Fill `.env` with the values printed in the title block:

| Variable            | Meaning          |
|---------------------|------------------|
| `FOLHAS_NAME`       | Student name     |
| `FOLHAS_COURSE`     | Course           |
| `FOLHAS_STUDENT_ID` | Student ID (RA)  |

Environment variables take precedence over `.env`.

## Usage

```bash
uv run folhas grid grid.pdf
uv run folhas sheet sheet.pdf --title "Orthographic views" --sheet 1/3 --scale 1:2
```

Without `--sheet` and `--scale` the fields are left blank to be filled in by hand.

Title block labels follow the system language (`LANGUAGE`, `LC_ALL`, `LANG`). English and
`pt_BR` are available.

## Development

```bash
make test       # tests with coverage
make lint       # ruff check + format check
make format     # ruff fix + format
make typecheck  # ty
make messages   # compile folhas/locale/*/LC_MESSAGES/folhas.po
```

Changes go through pull requests against `main`. Keep them small and run `make test lint
typecheck` before opening one.

## Deploy

There is nothing to deploy: this is a local command-line tool.

## Credits

The title block uses the TGL 31034-1 typeface by Peter Wiegel, licensed under
[CC BY 3.0 DE](http://creativecommons.org/licenses/by/3.0/de/).
