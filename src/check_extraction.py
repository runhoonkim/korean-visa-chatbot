
import json
import pandas as pd

with open(
    "data/processed/pages.json",
    encoding="utf-8"
) as f:
    pages = json.load(f)

df = pd.DataFrame(pages)

df["char_count"] = df["text"].str.len()

print(
    df.groupby("document_id")["char_count"]
    .agg(["count", "min", "median", "max"])
)

print("\nPages with little or no extracted text:")

print(
    df.loc[
        df["char_count"] < 100,
        ["document_id", "page", "char_count"]
    ].to_string(index=False)
)

print("\nExample: PDF page 14 of stay manual")

sample = df.loc[
    (df["document_id"] == "visa_stay")
    & (df["page"] == 14),
    "text"
].iloc[0]

print(sample[:2000])
