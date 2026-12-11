"""Extract page text from the visa manual PDFs into one JSON file.

Reads each document listed in DOCUMENTS from data/raw/ and writes one
record per page to data/processed/pages.json. The document id, title and
version are copied onto every record so later chunking and retrieval can
cite the source page.

Usage:
    python src/extract.py
"""

import json
from pathlib import Path

import pymupdf as fitz  # PyMuPDF, imported under its old name "fitz"

RAW_DIR = Path("data/raw")
OUTPUT_DIR = Path("data/processed")

# Source documents: the key is the stable id copied onto each page record.
DOCUMENTS = {
    "visa_issuance": {
        "filename": "visa_issuance.pdf",
        "title": "사증발급 안내 매뉴얼",
        "version": "2026-09",
    },
    "visa_stay": {
        "filename": "visa_stay.pdf",
        "title": "외국인체류 안내 매뉴얼",
        "version": "2026-09",
    },
    "visa_revisions": {
        "filename": "visa_revisions.pdf",
        "title": "사증·체류업무 매뉴얼 수정 이력",
        "version": "2026-09-18",
    },
}

def extract_pdf(document_id, metadata):
    """Extract sorted plain text and metadata from each page of a PDF.

    Args:
        document_id (str): Unique identifier for the document.
        metadata (dict): File info containing 'filename', 'title', and 'version'.

    Returns:
        list[dict]: Page records with document details, 1-based page numbers, and stripped text.
    """
    pdf_path = RAW_DIR / metadata["filename"]

    pages = []

    with fitz.open(pdf_path) as doc:
        for page_index, page in enumerate(doc):
            # sort=True orders blocks top-to-bottom, left-to-right, which
            # keeps multi-column tables and headings in reading order.
            text = page.get_text("text", sort=True)

            pages.append({
                "document_id": document_id,
                "document_title": metadata["title"],
                "version": metadata["version"],
                "page": page_index + 1,
                "text": text.strip(),
            })

    return pages

def main():
    """Extract every configured document and write data/processed/pages.json."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    all_pages = []

    for document_id, metadata in DOCUMENTS.items():
        pages = extract_pdf(document_id, metadata)
        
        all_pages.extend(pages) 

        print(
            f"{document_id}: {len(pages)} pages extracted"
        )
    
    output_path = OUTPUT_DIR / "pages.json"

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(
            all_pages,
            f,
            ensure_ascii=False,  # keep Korean readable in the JSON
            indent=2,
        )

    print(f"\nTotal pages: {len(all_pages)}")
    print(f"Saved to: {output_path}")

if __name__ == "__main__":
    main()
