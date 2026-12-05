import chromadb

from config import (
    client,
    EMBEDDING_MODEL,
    CHROMA_DIR,
    COLLECTION_NAME,
    TOP_K
)

from ingestion import (
    load_documents,
    chunk_documents
)


chroma_client = chromadb.PersistentClient(
    path=str(CHROMA_DIR)
)

collection = chroma_client.get_or_create_collection(
    name=COLLECTION_NAME
)

def generate_embeddings(texts):

    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=texts
    )

    embeddings = [
        item.embedding
        for item in response.data
    ]

    return embeddings

def index_documents():

    documents = load_documents()

    chunks = chunk_documents(documents)

    if not chunks:
        raise ValueError("No document chunks found.")

    texts = [
        chunk["text"]
        for chunk in chunks
    ]

    embeddings = generate_embeddings(texts)

    ids = [
        f"chunk_{i}"
        for i in range(len(chunks))
    ]

    metadatas = [
        {
            "source": chunk["source"],
            "page": chunk["page"],
            "chunk_start": chunk["chunk_start"]
        }
        for chunk in chunks
    ]

    existing_ids = collection.get()["ids"]

    if existing_ids:
        collection.delete(ids=existing_ids)

    collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )

    return {
        "documents_loaded": len(documents),
        "chunks_indexed": len(chunks)
    }

def retrieve_documents(question, top_k=TOP_K):

    document_count = collection.count()

    if document_count == 0:
        return []

    query_embedding = generate_embeddings(
        [question]
    )[0]

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, document_count)
    )

    retrieved_chunks = []

    for text, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):

        retrieved_chunks.append({
            "text": text,
            "source": metadata["source"],
            "page": metadata["page"],
            "distance": distance
        })

    return retrieved_chunks


if __name__ == "__main__":

    result = index_documents()

    print("Indexing result:", result)

    results = retrieve_documents(
        "What is RAG?"
    )

    for result in results:
        print("\nSource:", result["source"])
        print("Distance:", result["distance"])
        print("Text:", result["text"])