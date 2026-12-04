from app.retrieval.hybrid_retrival import hybrid_retriever
from app.generation.context_builder import build_context
from app.generation.generator import generate_answer
from app.ingestion.models import Chunk
from app.retrieval.vector_store import get_collection
from app.retrieval.bm25 import BM25Retriever
from functools import partial


def search_knowledge_base(query:str, bm25_retriever:BM25Retriever)->dict:
    """Search the interview preparation PDF and return relevant context."""
    # Step 1: Hybrid retrieval
    retrieved_chunks = hybrid_retriever(bm25_retriever=bm25_retriever, question=query, dense_k=10, bm25_k=10, final_k=5)
    if not retrieved_chunks:
        return {
            "has_results": False,
            "context": "",
            "sources": []
        }
    # Step 2: Convert dictionaries into Chunk objects
    chunks = [
        Chunk(
            text=c["text"],
            source=c["source"],
            page=c["page"],
            chunk_index=c["chunk_index"]
        )
        for c in retrieved_chunks
    ]
     # Step 3: Build context
    context, selected_chunks = build_context(chunks, max_tokens=1500)
     # Step 4: Collect source information
    sources = [{"source": chunk.source, "page": chunk.page} for chunk in selected_chunks]
    return {
        "has_results": bool(context),
        "context": context,
        "sources": sources
    }

# def answer_question(bm25_retriever,question:str,):
#      # Step 1: Retrieve relevant chunks
#      chunks = hybrid_retriever(bm25_retriever=bm25_retriever, question=question, dense_k=10, bm25_k=10, final_k=5)
#      print("\nNumber of retrieved chunks:", len(chunks))
#      print("\nRetrieved data:", chunks)
      
#      if not chunks:
#          return "I don't have enough information to answer this question."
#      # step 2: Build context from the retrieved chunks
#      chunks = [Chunk( text=c["text"],source=c["source"],page=c["page"],chunk_index=c["chunk_index"],)
    
#      for c in chunks
   
#      ]
#      context, selected_chunks = build_context(chunks, max_tokens=1500)
#      # Step 3: Generate answer 
#      answer = generate_answer(context, question)
#      return answer, selected_chunks
 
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

     
# if __name__ == "__main__":
#     question = input("\nEnter your question: ")
#     try:
#         bm25_retriever = get_bm25_retriever()
#         search_tool = partial(  search_knowledge_base, bm25_retriever=bm25_retriever)
#         answer = generate_answer(
#           question=question,
#           search_tool=search_tool
#         )
        
#         print("\nGenerated Answer:")
#         print(answer) 
#         print("\nSources Used:")
#         # for source in sources:
#         #     print(f"{source['source']} - Page {source['page']}")
#     except Exception as e:
#         import traceback
#         traceback.print_exc()
       