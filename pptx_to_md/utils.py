from pathlib import Path
from typing import Tuple


def parse_pdf_section_and_base(pdf_path: Path) -> Tuple[str, str]:
    """Given a PDF Path, return (section, file_base).

    If the stem contains a double-underscore (section__filebase) that is used.
    Otherwise return ("misc", stem).
    """
    stem = Path(pdf_path).stem
    if "__" in stem:
        section, file_base = stem.split("__", 1)
    else:
        section = "misc"
        file_base = stem

    return section.lower(), file_base.lower()


def parse_pptx_stem(stem: str) -> Tuple[str, str]:
    """Parse a pptx stem like 'section_filebase' into (section, file_base).

    Falls back to ('misc', stem) when no underscore found.
    """
    if "_" in stem:
        section, file_base = stem.split("_", 1)
    else:
        section = "misc"
        file_base = stem

    return section.lower(), file_base.lower()
