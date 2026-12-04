# Day 43 — Final AI Engineering Project: Project Selection and Architecture

## Project

**AI Knowledge Assistant — Chat with Your Documents**

An AI-powered application that answers questions using user-provided PDF and Markdown documents. It uses RAG to retrieve relevant information, generate grounded answers, and provide source references.

## Learning Objectives

- Select and define a practical AI engineering project.
- Design a complete RAG application architecture.
- Understand document ingestion and retrieval workflows.
- Separate application responsibilities into Python modules.
- Define functional and non-functional requirements.
- Plan evaluation, monitoring, and safety checks.

## Technology Stack

- Python
- OpenAI API
- `text-embedding-3-small`
- `gpt-4.1-mini`
- ChromaDB
- FastAPI
- pypdf
- pytest

## Planned Features

1. Load PDF and Markdown documents.
2. Split documents into chunks.
3. Generate and store embeddings.
4. Retrieve relevant document chunks.
5. Generate answers using an LLM.
6. Display source references.
7. Handle questions without supporting information.
8. Track latency, token usage, and errors.
9. Evaluate answer quality.
10. Apply basic safety controls.

## Project Modules

- `config.py` — configuration and environment variables
- `ingestion.py` — document loading and chunking
- `retrieval.py` — embeddings and vector search
- `generation.py` — LLM answer generation
- `evaluation.py` — answer evaluation
- `safety.py` — safety checks
- `app.py` — application entry point and API

## Practical Work

- Defined the project description.
- Documented functional and non-functional requirements.
- Designed the RAG pipeline.
- Selected the technology stack.
- Created a sample Markdown knowledge document.
- Prepared an initial evaluation dataset.
- Identified quality, monitoring, and safety requirements.

## Key Takeaways

- A good AI project starts with a clearly defined problem.
- RAG combines document retrieval with language generation.
- Ingestion and question answering are separate workflows.
- Modular code makes applications easier to maintain and test.
- Evaluation and safety should be considered from the beginning.

## GitHub

```bash
git add Day_43/
git commit -m "Complete Day 43 capstone project architecture"
git push
```