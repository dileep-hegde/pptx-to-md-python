import os
from pathlib import Path
from .pptx_converter import convert_pptx_to_pdf
from .pdf_images import process_to_markdown
from .utils import parse_pptx_stem


def main(source_dir: str | Path = "."):
    source_dir = Path(source_dir)
    pptx_files = list(source_dir.glob("*.pptx"))

    if not pptx_files:
        print("No .pptx files found in the current directory.")
        return

    for pptx in pptx_files:
        print(f"--- Starting: {pptx.name} ---")
        stem = pptx.stem
        section, file_base = parse_pptx_stem(stem)

        pdf_file = convert_pptx_to_pdf(pptx)

        if pdf_file and os.path.exists(pdf_file):
            pdf_path_obj = Path(pdf_file)
            new_pdf_name = f"{section}__{file_base}.pdf"
            new_pdf_path = pdf_path_obj.with_name(new_pdf_name)
            try:
                os.replace(pdf_file, new_pdf_path)
                pdf_file = str(new_pdf_path)
            except Exception:
                pdf_file = str(pdf_file)

            process_to_markdown(pdf_file)

        print(f"--- Finished: {pptx.name} ---\n")


if __name__ == "__main__":
    main()
