import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from generation import ask_knowledge_assistant
from retrieval import collection


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


app = FastAPI(
    title="AI Knowledge Assistant",
    description="A document-based RAG application",
    version="1.0.0"
)


class QuestionRequest(BaseModel):

    question: str = Field(
        min_length=1,
        max_length=2000
    )


@app.get("/")
def home():

    return {
        "message": "AI Knowledge Assistant is running",
        "version": "1.0.0"
    }


@app.get("/health")
def health():

    return {
        "status": "healthy",
        "indexed_chunks": collection.count()
    }


@app.post("/ask")
def ask(request: QuestionRequest):

    try:

        result = ask_knowledge_assistant(
            request.question
        )

        return result

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:

        logger.error("Answer generation failed.")

        raise HTTPException(
            status_code=500,
            detail="Unable to generate an answer."
        )