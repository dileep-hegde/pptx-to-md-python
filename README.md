# PPTX → PDF → Images → Markdown

Convert PowerPoint `.pptx` files into images and simple Markdown that references those images. Intended for Windows where PowerPoint is available (uses the PowerPoint COM API) and `pdf2image` is used to render PDF pages into images.

Features
- Convert `.pptx` → `.pdf` using PowerPoint COM (Windows only).
- Convert PDF pages to JPEG images using `pdf2image` + Poppler.
- Produce per-slide images and a simple Markdown file per PPTX.
- Group outputs by `section` when input filenames follow the `section_filebase.pptx` convention.

Requirements
- Windows with Microsoft PowerPoint installed.
- Python 3.10+.
- Poppler installed and its `bin` directory on `PATH` (required by `pdf2image`).

Quick start

Recommended (isolated virtual environment)

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install --upgrade pip
pip install comtypes pdf2image
pip install .
```

System-wide / simpler (no venv)

```bash
pip install comtypes pdf2image
pip install .
```

Install Poppler for Windows and add its `bin` to your `PATH`.

Run the CLI (from any folder containing `.pptx` files):

```bash
python -m pptx_to_md.cli
```

Behavior notes
- If a PPTX filename is `section_filebase.pptx`, outputs will be grouped under the `section` folder and markdown file will be named `filebase.md`.
- Temporary PDFs are renamed to `section__filebase.pdf` internally so the image/markdown pipeline can infer section + base name.

Project layout
- `pyproject.toml` — project metadata and dependency declaration.
- `pptx_to_md/` — package code:
  - `cli.py` — command-line `main()` (entrypoint when running module).
  - `pptx_converter.py` — PPTX → PDF conversion logic using COM.
  - `pdf_images.py` — PDF → images + Markdown generation.
  - `utils.py` — filename parsing helpers.

Troubleshooting
- If you don't want to install the package, ensure dependencies are installed and run directly from the project root:

```bash
pip install comtypes pdf2image
python -m pptx_to_md.cli
```

- If you see import-time warnings, run the module as shown above or import `pptx_to_md` and call `pptx_to_md.main()` (the package lazily imports the CLI to avoid runtime warnings).

License
- MIT (see project metadata).

Questions or changes
- Open an issue or update the README if you want examples, flags, or an installed console script restored.
