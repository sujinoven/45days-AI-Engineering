from pypdf import PdfReader

from config import (
    DOCUMENTS_DIR,
    CHUNK_SIZE,
    CHUNK_OVERLAP
)


def load_documents():
    documents = []

    for file_path in sorted(DOCUMENTS_DIR.glob("*")):

        if file_path.suffix.lower() == ".md":

            text = file_path.read_text(
                encoding="utf-8"
            )

            documents.append({
                "text": text,
                "source": file_path.name,
                "page": 0
            })

        elif file_path.suffix.lower() == ".pdf":

            reader = PdfReader(file_path)

            for page_number, page in enumerate(
                reader.pages, start=1
            ):

                text = page.extract_text() or ""

                if text.strip():
                    documents.append({
                        "text": text,
                        "source": file_path.name,
                        "page": page_number
                    })

    return documents

def chunk_documents(documents):

    chunks = []

    step = CHUNK_SIZE - CHUNK_OVERLAP

    for document in documents:

        text = document["text"].strip()

        for start in range(0, len(text), step):

            chunk_text = text[
                start:start + CHUNK_SIZE
            ]

            if chunk_text.strip():

                chunks.append({
                    "text": chunk_text,
                    "source": document["source"],
                    "page": document["page"],
                    "chunk_start": start
                })

            if start + CHUNK_SIZE >= len(text):
                break

    return chunks