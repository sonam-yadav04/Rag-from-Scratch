from app.retrieval.hybrid_retrival import hybrid_retriever
from app.generation.context_builder import build_context
from app.generation.generator import generate_answer
from app.ingestion.models import Chunk
from app.retrieval.vector_store import get_collection
from app.retrieval.bm25 import BM25Retriever

def answer_question(bm25_retriever,question:str):
     # Step 1: Retrieve relevant chunks
     chunks = hybrid_retriever(bm25_retriever=bm25_retriever, question=question, dense_k=10, bm25_k=10, final_k=5)
     print("\nNumber of retrieved chunks:", len(chunks))
     print("\nRetrieved data:", chunks)
      
     if not chunks:
         return "I don't have enough information to answer this question."
     # step 2: Build context from the retrieved chunks
     chunks = [Chunk( text=c["text"],source=c["source"],page=c["page"],chunk_index=c["chunk_index"],)
    
     for c in chunks
   
     ]
     context, selected_chunks = build_context(chunks, max_tokens=1500)
     # Step 3: Generate answer 
     answer = generate_answer(context, question)
     return answer, selected_chunks
 
def get_bm25_retriever():
    collection = get_collection()
    stored = collection.get(include=["metadatas", "documents"])
    documents = []
    for chunk_id ,text, metadata in zip(stored["ids"], stored["documents"], stored["metadatas"]):
        documents.append({
            "id":chunk_id,
            "text":text,
            "source":metadata["source"],
            "page":metadata["page"],
            "chunk_index":metadata["chunk_index"]
        }) 
    return BM25Retriever(documents=documents)   
     
if __name__ == "__main__":
    question = input("\nEnter your question: ")
    try:
        bm25_retriever = get_bm25_retriever()
        answer, selected_chunks = answer_question(
          question=question,
          bm25_retriever=bm25_retriever,
        )

        print("\nGenerated Answer:")
        print(answer) 
        print("\nSources Used:")
        for chunk in selected_chunks:
            print(f"{chunk.source} - Page {chunk.page}")
    except Exception as e:
        import traceback
        traceback.print_exc()
       