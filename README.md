**ResearchAnalysis — RAG demo with Ollama + LangChain + Chroma**

- **Project:** RAG demo that ingests a PDF, builds embeddings with Ollama, stores vectors in Chroma, and answers questions via a Chat LLM.

**Requirements**
- **Python:** 3.10+ (configured environment available).
- **Virtualenv:** existing `venv` in the project root.
- **Ollama:** Ollama CLI/daemon installed and running locally.
- **Dependencies:** Install Python packages from `requirements.txt`.

**Setup**
- Activate the existing virtual environment (Windows PowerShell/CMD):

```powershell
# PowerShell
.\venv\Scripts\Activate.ps1

# CMD
venv\Scripts\activate
```

- Install dependencies:

```bash
pip install -r requirements.txt
```

**Models**
- Embeddings model used in `ingest.py`: `nomic-embed-text`.
- Chat model used in `query.py`: `qwen2.5-coder` (replace with a model available locally).

Useful Ollama commands:

```bash
ollama list                # show installed/available models
ollama pull <model-name>   # download a model (e.g. ollama pull qwen2.5-coder)
```

If you see `model 'xxx' not found`, run `ollama list` to confirm the exact model name and `ollama pull` to install it.

**Usage**
- Ingest a PDF and build the Chroma DB:

```bash
python ingest.py
```

- Run the interactive RAG chatbot:

```bash
python query.py
```

Notes:
- `ingest.py` saves the vector DB to `./chroma_db`.
- Adjust model names in `ingest.py` and `query.py` to match what's shown by `ollama list`.

**Files**
- [ingest.py](ingest.py) — loads PDF, splits text, computes embeddings, persists Chroma DB.
- [query.py](query.py) — loads the Chroma DB, performs similarity search, and queries the chat model.
- [requirements.txt](requirements.txt) — Python dependencies.

**Troubleshooting**
- "model '... not found'": confirm model name with `ollama list` and `ollama pull <name>`.
- Permissions or network issues when pulling models: check Ollama daemon logs and network.

**Next Steps**
- Add a small `data/` README to track source PDFs.
- Consider adding a requirements file with pinned versions (`pip freeze > requirements.txt`) after verifying a working environment.

Happy testing — ask if you want me to pin dependencies or add a sample `data/` PDF.
