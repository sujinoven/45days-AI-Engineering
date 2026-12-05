import json
import time
import logging

from config import client, CHAT_MODEL

from retrieval import retrieve_documents

from safety import (
    validate_question,
    SYSTEM_INSTRUCTIONS
)


logger = logging.getLogger(__name__)


def build_context(retrieved_chunks):

    context = []

    for index, chunk in enumerate(
        retrieved_chunks, start=1
    ):

        context.append({
            "source_id": index,
            "source": chunk["source"],
            "page": chunk["page"],
            "text": chunk["text"]
        })

    return context

def ask_knowledge_assistant(question):

    start_time = time.perf_counter()

    question = validate_question(question)

    retrieved_chunks = retrieve_documents(question)

    if not retrieved_chunks:

        return {
            "question": question,
            "answer": "No documents are available.",
            "sources": [],
            "latency_seconds": round(
                time.perf_counter() - start_time, 3
            ),
            "input_tokens": 0,
            "output_tokens": 0
        }

    context = build_context(retrieved_chunks)

    response = client.responses.create(
        model=CHAT_MODEL,
        instructions=SYSTEM_INSTRUCTIONS,
        input=json.dumps({
            "question": question,
            "document_context": context
        }),
        max_output_tokens=500
    )

    if response.status != "completed":
        raise RuntimeError(
            "Answer generation did not complete."
        )

    answer = response.output_text

    if not answer.strip():
        raise RuntimeError(
            "The model returned an empty answer."
        )

    latency = time.perf_counter() - start_time

    sources = [
        {
            "source_id": index,
            "source": chunk["source"],
            "page": chunk["page"]
        }
        for index, chunk in enumerate(
            retrieved_chunks, start=1
        )
    ]

    result = {
        "question": question,
        "answer": answer,
        "sources": sources,
        "latency_seconds": round(latency, 3),
        "input_tokens": (
            response.usage.input_tokens
            if response.usage else 0
        ),
        "output_tokens": (
            response.usage.output_tokens
            if response.usage else 0
        )
    }

    logger.info(
        "Request completed: latency=%s, "
        "input_tokens=%s, output_tokens=%s",
        result["latency_seconds"],
        result["input_tokens"],
        result["output_tokens"]
    )

    return result

if __name__ == "__main__":

    logging.basicConfig(level=logging.INFO)

    result = ask_knowledge_assistant(
        "What is RAG?"
    )

    print(json.dumps(result, indent=4))