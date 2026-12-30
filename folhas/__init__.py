import gettext
from pathlib import Path

PACKAGE_DIR = Path(__file__).parent


def translator():
    return gettext.translation("folhas", localedir=PACKAGE_DIR / "locale", fallback=True).gettext
