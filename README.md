# ShopEasy Support Chatbot

A Streamlit chatbot that answers customer questions using only ShopEasy's policy documents.
Visitors can ask questions; they cannot upload or change anything.

## How it works

1. The question is embedded with `all-MiniLM-L6-v2`.
2. FAISS finds the closest document chunks.
3. Groq writes an answer from those chunks only, and the app shows the source file.
4. If nothing relevant is found, the app says so.

## Files

| File | Purpose |
|---|---|
| `app.py` | Chat page |
| `rag.py` | Loads and searches the FAISS index |
| `llm.py` | Calls the Groq API |
| `config.py` | Settings |
| `vector_store/` | `index.faiss` and `chunks.json` |

## Run locally

Create `.streamlit/secrets.toml` (ignored by Git) containing:

    GROQ_API_KEY = "your-key-here"

Then run:

    pip install -r requirements.txt
    streamlit run app.py

## Deploy on Streamlit Community Cloud

1. Create an app from this repository with `app.py` as the main file.
2. In the app's Secrets settings, add `GROQ_API_KEY = "your-key-here"`.

## Update the documents

Rebuild `index.faiss` and `chunks.json` together and replace both files.
Everything in `chunks.json` is readable by anyone who can see this repository,
so include customer-facing documents only.
