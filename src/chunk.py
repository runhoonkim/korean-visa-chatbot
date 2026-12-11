
import json
from pathlib import Path

import tiktoken


INPUT_PATH = Path("data/processed/pages.json")
OUTPUT_PATH = Path("data/processed/chunks.json")

CHUNK_SIZE = 700
CHUNK_OVERLAP = 100

# Tokenizer used for OpenAI embedding models
encoding = tiktoken.get_encoding("cl100k_base")


def split_text(text, chunk_size=CHUNK_SIZE,
               overlap=CHUNK_OVERLAP):

    tokens = encoding.encode(text)

    chunks = []

    start = 0

    while start < len(tokens):

        end = start + chunk_size

        chunk_tokens = tokens[start:end]

        chunk_text = encoding.decode(chunk_tokens)

        if chunk_text.strip():
            chunks.append(chunk_text.strip())

        start += chunk_size - overlap

    return chunks


def create_chunks(pages):

    all_chunks = []

    for page in pages:

        text = page["text"]

        # Skip empty pages
        if not text.strip():
            continue

        page_chunks = split_text(text)

        for chunk_index, chunk_text in enumerate(
            page_chunks
        ):

            chunk = {
                "chunk_id": (
                    f"{page['document_id']}_"
                    f"{page['page']}_"
                    f"{chunk_index}"
                ),

                "document_id": page["document_id"],
                "document_title": page["document_title"],
                "version": page["version"],

                "page": page["page"],

                "chunk_index": chunk_index,

                "text": chunk_text,
            }

            all_chunks.append(chunk)

    return all_chunks


def main():

    with open(INPUT_PATH, encoding="utf-8") as f:
        pages = json.load(f)

    chunks = create_chunks(pages)

    OUTPUT_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:

        json.dump(
            chunks,
            f,
            ensure_ascii=False,
            indent=2
        )

    print(f"Total pages: {len(pages)}")
    print(f"Total chunks: {len(chunks)}")

    print(f"Saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
