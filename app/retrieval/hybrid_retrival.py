from app.retrieval.retriever import retrieve
from app.retrieval.fusion import reciprocal_rank_fusion
from app.retrieval.bm25 import BM25Retriever
from app.ingestion.models import Chunk

def hybrid_retriever(
    question:str,
    bm25_retriever:BM25Retriever,
    dense_k:int = 10,
    bm25_k :int=10,
    final_k:int = 5
    
)->list[dict]:
    # Step 1: Dense vector retrieval
    dense_res = retrieve(question=question, k=dense_k, min_score=0.30)
    
    # Step 2: Convert dense chunks into dictionaries
    dense_res = [
        {
            "id":(
                f"{chunk.source}_page{chunk.page}"
                f"_chunk{chunk.chunk_index}"
            ),
            "text":chunk.text,
            "source":chunk.source,
            "page":chunk.page,
            "chunk_index":chunk.chunk_index,
        }
        for chunk in dense_res
    ]
   #   Step 3: BM25 retrieval
   
    BM25_res = bm25_retriever.search(query=question,k=bm25_k )
    
    #combine using RRF
     # Step 4: Combine rankings using RRF
   
    fused_res = reciprocal_rank_fusion(
        [dense_res,BM25_res]
        
    ) 
    
    #return final top_k =5 chuks
    print("chunk fuesed successfully!!!!!!!!!!")
    return fused_res[:final_k]  
   
   
   
    
