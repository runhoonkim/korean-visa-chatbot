
import json
import pandas as pd

with open(
    "data/processed/chunks.json",
    encoding="utf-8"
) as f:
    chunks = json.load(f)

df = pd.DataFrame(chunks)

df["token_count"] = df["text"].apply(
    lambda text: len(
        __import__("tiktoken")
        .get_encoding("cl100k_base")
        .encode(text)
    )
)

print("Total chunks:", len(df))

print("\nChunks by document:")

print(
    df.groupby("document_id")["chunk_id"]
    .count()
)

print("\nToken statistics:")

print(
    df["token_count"].describe()
)

print("\nExample chunk:")

print(df.iloc[0]["text"])
