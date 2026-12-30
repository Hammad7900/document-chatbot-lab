# Document chatbot lab

Search editable text with passage references or try the offline FAQ bot. The browser uses lexical retrieval and returns excerpts without calling a hosted language model.

## Run locally

Download the repository, extract it and open `index.html` in a modern browser. No install or account is needed for the browser examples.

## Examples

- [Offline FAQ bot](offline-faq-bot.html)
- [Document Q&A](document-ai.html)

## Additional source

- `chunking.py` — Section-aware chunking extracted from the RAG notebook. Run python chunking.py to see a sample. Model calls, provider settings, original documents and stored output are omitted.

## Scope

This public portfolio edition demonstrates selected interactions with sample data. Some examples were rebuilt for offline use. External integrations, customer records and production settings are excluded.

Muhammad Hammad Ali

## More code

[Semantic retrieval](retrieval.py) uses the original notebook’s normalized embeddings and FAISS search class with a new example. Install `faiss-cpu` and `sentence-transformers`, then run `python retrieval.py /path/to/local/model` with a compatible local sentence encoder. No model files are included. The example retrieves supporting text and does not generate answers using an external service.
