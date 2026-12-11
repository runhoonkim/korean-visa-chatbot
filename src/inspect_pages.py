"""Dump details for PDF pages that looked wrong after extraction.

For each page listed in SUSPICIOUS_PAGES this prints the text, image and
drawing counts, and saves a 2x PNG under data/processed/qa_pages/ so the
page can be checked by eye. Page numbers are 1-based, matching the "page"
field in pages.json. This is a throwaway QA helper; the PNG output dir is
git-ignored.

Usage:
    python src/inspect_pages.py
"""

import fitz
from pathlib import Path


PDF_FILES = {
    "visa_issuance": "data/raw/visa_issuance.pdf",
    "visa_stay": "data/raw/visa_stay.pdf",
}

# Pages flagged by src/check_extraction.py; numbers are 1-based.
SUSPICIOUS_PAGES = {
    "visa_issuance": [278, 346, 354, 398, 440, 450, 453, 456, 482],
    "visa_stay": [1, 48, 128, 130, 480, 541, 583,
                  678, 681, 684, 710, 762, 775],
}

OUTPUT_DIR = Path("data/processed/qa_pages")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


for document_id, pdf_path in PDF_FILES.items():

    with fitz.open(pdf_path) as doc:

        for page_number in SUSPICIOUS_PAGES[document_id]:

            page = doc[page_number - 1]

            # Unsorted text, to see what PyMuPDF returns before sorting.
            text = page.get_text("text")

            # Lots of images or drawings with little text usually means the
            # content lives in a figure or a scanned table.
            images = page.get_images(full=True)
            drawings = page.get_drawings()

            print("=" * 60)
            print(f"Document: {document_id}")
            print(f"Page: {page_number}")
            print(f"Characters: {len(text)}")
            print(f"Images: {len(images)}")
            print(f"Drawings: {len(drawings)}")
            print(text[:500])

            # Save a page image at 2x zoom so the PNG text stays readable.
            pix = page.get_pixmap(
                matrix=fitz.Matrix(2, 2),
                alpha=False
            )

            output_path = (
                OUTPUT_DIR /
                f"{document_id}_page_{page_number}.png"
            )

            pix.save(output_path)

print("\nInspection completed.")
