import fitz

pdf_path = "data/visa_manual.pdf"

doc = fitz.open(pdf_path)

pages = []

for page_number, page in enumerate(doc):
    text = page.get_text()

    pages.append({
        "page": page_number + 1,
        "text": text
    })

print(f"Pages: {len(pages)}")
print(pages[0]["text"][:1000])