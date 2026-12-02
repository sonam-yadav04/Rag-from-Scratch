
from app.retrieval.vector_store import get_collection
from app.retrieval.bm25 import BM25Retriever
from app.retrieval.hybrid_retrival import hybrid_retriever


def test_hybrid_retrieval():

    # Load chunks from ChromaDB
    collection = get_collection()

    stored = collection.get(
        include=["documents", "metadatas"]
    )

    assert stored["ids"], "ChromaDB is empty. Ingest documents first."

    # Prepare documents for BM25
    documents = []

    for chunk_id, text, metadata in zip(
        stored["ids"],
        stored["documents"],
        stored["metadatas"]
    ):
        documents.append({
            "id": chunk_id,
            "text": text,
            "source": metadata["source"],
            "page": metadata["page"],
            "chunk_index": metadata["chunk_index"]
        })

    # Initialize BM25
    bm25_retriever = BM25Retriever(documents)

    # Execute hybrid retrieval
    question = "What does this document explain?"

    results = hybrid_retriever(
        question=question,
        bm25_retriever=bm25_retriever
    )

    # Assertions
    assert isinstance(results, list)
    assert len(results) <= 5

    for result in results:
        assert "id" in result
        assert "text" in result
        assert "rrf_score" in result

    print(f"\nRetrieved {len(results)} chunks successfully!")
