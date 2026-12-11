---
name: visa-rag
description: Instructions for developing and maintaining the Korean visa RAG chatbot, including PDF processing, chunking, embeddings, retrieval, and multilingual answer generation.
---

# Korean Visa RAG Development

## Project context
- This project answers Korean visa questions.
- Supported languages: Korean, Vietnamese, and English.
- The original Korean government manuals are the primary sources.
- Answers must be grounded in retrieved source passages.

## Development rules
1. Preserve document title, version, page, and chunk ID.
2. Never invent visa requirements.
3. Include source references in generated answers.
4. Prefer PostgreSQL with pgvector for the target architecture.
5. Keep document processing separate from the API backend.
6. Explain important implementation decisions.

## Testing rules
1. Test Korean, Vietnamese, and English queries.
2. Test exact visa codes such as D-10 and E-7-4R.
3. Test questions that cannot be answered from the documents.
4. Check whether retrieved passages actually support the answer.
