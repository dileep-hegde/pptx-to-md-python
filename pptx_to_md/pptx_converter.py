import os
from pathlib import Path
import comtypes.client


def convert_pptx_to_pdf(pptx_path):
    """Convert a PPTX file to PDF using PowerPoint COM on Windows.

    Returns the absolute PDF path on success, or None on failure.
    """
    pptx_path = Path(pptx_path)
    abs_pptx = str(pptx_path.resolve())
    abs_pdf = abs_pptx[:-len(pptx_path.suffix)] + ".pdf"

    powerpoint = comtypes.client.CreateObject("Powerpoint.Application")
    powerpoint.Visible = 1

    try:
        deck = powerpoint.Presentations.Open(abs_pptx, WithWindow=False)
        # 32 is the constant for PDF format
        deck.SaveAs(abs_pdf, 32)
        deck.Close()
        return abs_pdf
    except Exception as exc:
        print(f"Error converting {pptx_path}: {exc}")
        return None
    finally:
        try:
            powerpoint.Quit()
        except Exception:
            pass
