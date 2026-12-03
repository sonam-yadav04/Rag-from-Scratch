
from app.ingestion.cleaner import clean_pdf
from app.ingestion.chunker import chunk_pages
from app.retrieval.embedder import embed_texts
from app.retrieval.vector_store import add_chunks, get_collection


PDF_PATH = "data/documents/Lashvae_Interview_Prep.pdf"


def ingest_pdf():
    # Step 1: Load and clean PDF
    pages = clean_pdf(PDF_PATH)
    print(f"Pages cleaned: {len(pages)}")

    # Step 2: Create chunks
    chunks = chunk_pages(pages, size=500, overlap=100)
    print(f"Chunks created: {len(chunks)}")

    if not chunks:
        raise ValueError("No chunks generated from PDF")

    # Step 3: Generate embeddings
    texts = [chunk.text for chunk in chunks]
    vectors = embed_texts(texts)
    print(f"Embeddings generated: {len(vectors)}")

    # Step 4: Store in ChromaDB
    add_chunks(chunks, vectors)

    collection = get_collection()
    print(f"Total chunks in ChromaDB: {collection.count()}")

    # Step 5: Verify stored document
    stored = collection.get(include=["metadatas"])
    sources = set(
        metadata["source"]
        for metadata in stored["metadatas"]
    )
    print("Stored PDF sources:", sources)


if __name__ == "__main__":
    ingest_pdf()
