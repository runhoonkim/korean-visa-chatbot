import json
from pathlib import Path

import pymupdf as fitz #PyMuPDF

RAW_DIR = Path("data/raw")
OUTPUT_DIR = Path("data/processed")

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
            ensure_ascii=False,
            indent=2,
        )

    print(f"\nTotal pages: {len(all_pages)}")
    print(f"Saved to: {output_path}")

if __name__ == "__main__":
    main()