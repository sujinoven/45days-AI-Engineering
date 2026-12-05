# Day 44 — Final AI Engineering Project: Implementation

## Project

**AI Knowledge Assistant — Chat with Your Documents**

A document-based AI application that uses Retrieval-Augmented Generation (RAG) to answer questions using PDF and Markdown documents.

## Learning Objectives

- Implement a complete RAG application.
- Build modular Python components.
- Load and process PDF and Markdown documents.
- Generate and store document embeddings.
- Implement semantic retrieval using ChromaDB.
- Generate grounded answers with source references.
- Apply input validation and basic AI safety controls.
- Track response latency and token usage.
- Expose the application through FastAPI.

## Topics Covered

1. Application configuration
2. Document ingestion
3. Overlapping document chunking
4. OpenAI embeddings
5. Persistent vector databases
6. Semantic similarity search
7. RAG answer generation
8. Source references
9. Input validation and AI safety
10. Logging and observability
11. FastAPI development
12. API testing

## Files

- `44_capstone_implementation.ipynb` — application testing and practical exercises
- `Final_Project/config.py` — application configuration
- `Final_Project/ingestion.py` — document loading and chunking
- `Final_Project/retrieval.py` — embeddings and vector retrieval
- `Final_Project/generation.py` — RAG answer generation
- `Final_Project/safety.py` — input validation and safety instructions
- `Final_Project/app.py` — FastAPI application

## Libraries

- Python
- OpenAI
- ChromaDB
- pypdf
- python-dotenv
- FastAPI
- Uvicorn
- Pydantic
- Requests

## Practical Work

- Implement document ingestion for PDF and Markdown files.
- Split documents into overlapping chunks.
- Generate and store embeddings in ChromaDB.
- Retrieve relevant document chunks.
- Generate grounded answers using retrieved context.
- Include source references in API responses.
- Measure response latency and token usage.
- Build and test FastAPI endpoints.
- Test answerable and unanswerable questions.

## Run the Application

Navigate to the Final_Project directory.

```bash
python -m pip install -r requirements.txt
python retrieval.py
python -m uvicorn app:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

## Key Takeaways

- Modular architecture improves maintainability.
- Persistent vector databases preserve indexed information.
- RAG combines semantic retrieval with LLM generation.
- Source metadata supports answer verification.
- Observability helps monitor application performance.
- Input validation and safety controls are essential.
- FastAPI exposes AI functionality through reusable API endpoints.

## Limitations

The application is a local educational prototype. It requires further evaluation, citation verification, authentication, improved retrieval, and production security controls before public deployment.

## GitHub

```bash
git add Day_44/ Final_Project/ .gitignore
git commit -m "Complete Day 44 AI Knowledge Assistant implementation"
git push
```