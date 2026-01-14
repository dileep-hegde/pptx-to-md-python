"""pptx_to_md package

Public API:
- `convert_pptx_to_pdf(pptx_path)`
- `process_to_markdown(pdf_path, output_dir)`
- `main()` CLI entrypoint (lazy-imported)
"""

from .pptx_converter import convert_pptx_to_pdf
from .pdf_images import process_to_markdown


def main(*args, **kwargs):
	"""Lazy wrapper that imports the CLI entrypoint on demand.

	This avoids importing `pptx_to_md.cli` during package import,
	which prevents runtime warnings when running `python -m
	pptx_to_md.cli`.
	"""
	from .cli import main as _main

	return _main(*args, **kwargs)


__all__ = ["convert_pptx_to_pdf", "process_to_markdown", "main"]
