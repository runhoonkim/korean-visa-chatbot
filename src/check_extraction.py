"""Print a quick health check of the extracted manual pages.

Loads data/processed/pages.json and reports how much text each document
produced plus the pages that look empty. Those are usually scanned pages
or tables PyMuPDF could not read, so check them before blaming the
chunker. Run after src/extract.py.

Usage:
    python src/check_extraction.py
"""

import json

import pandas as pd

PAGES_PATH = "data/processed/pages.json"
MIN_CHARS = 100  # below this, a page probably held an image or table

with open(PAGES_PATH, encoding="utf-8") as f:
    pages = json.load(f)

df = pd.DataFrame(pages)

# Per-page character counts drive the empty-page and outlier checks below.
df["char_count"] = df["text"].str.len()

# Spread per document: a low median means extraction went badly there.
print(
    df.groupby("document_id")["char_count"]
    .agg(["count", "min", "median", "max"])
)

print("\nPages with little or no extracted text:")

print(
    df.loc[
        df["char_count"] < MIN_CHARS,
        ["document_id", "page", "char_count"]
    ].to_string(index=False)
)

print("\nExample: PDF page 14 of stay manual")

# Eyeball one known page to confirm Korean text is intact and in order.
sample = df.loc[
    (df["document_id"] == "visa_stay")
    & (df["page"] == 14),
    "text"
].iloc[0]

print(sample[:2000])
