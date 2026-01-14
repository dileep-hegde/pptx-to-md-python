from pathlib import Path
from pdf2image import convert_from_path
from .utils import parse_pdf_section_and_base


def process_to_markdown(pdf_path, output_dir="markdown_output"):
    """Extract images from a PDF and write Markdown with image links.

    The PDF name may be encoded as 'section__filebase.pdf' to control output folders.
    """
    pdf_path = Path(pdf_path)
    base_path = Path(output_dir)

    section, file_base = parse_pdf_section_and_base(pdf_path)

    md_images_folder = base_path / "images" / section
    md_images_folder.mkdir(parents=True, exist_ok=True)

    print(f"Generating images for: {file_base} (section: {section})...")
    pages = convert_from_path(str(pdf_path), thread_count=4)

    md_content = f"# {file_base}\n\n"

    for i, page in enumerate(pages):
        page_num = i + 1
        image_filename = f"{file_base}_slide_{page_num}.jpg"
        image_save_path = md_images_folder / image_filename

        page.save(image_save_path, "JPEG")

        md_content += f"![{file_base} Slide {page_num}](../images/{section}/{image_filename})\n\n---\n\n"

    md_section_folder = base_path / section
    md_section_folder.mkdir(parents=True, exist_ok=True)
    md_file_path = md_section_folder / f"{file_base}.md"
    with open(md_file_path, "w", encoding="utf-8") as f:
        f.write(md_content)
