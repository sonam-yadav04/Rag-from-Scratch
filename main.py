from dotenv import load_dotenv
from fastapi import FastAPI
# from app.data import documents
from pydantic import BaseModel
from app.generation.generator import generate_answer
from app.generation.rag_pipeline import search_knowledge_base, get_bm25_retriever
from functools import partial
from fastapi import HTTPException

load_dotenv()
app = FastAPI(title="RAG From Scratch")

# app.include_router(
#     documents,
#     prefix="/documents",
#     tags=["Documents"]
# )


@app.get("/health", tags=["Health"])
def health_check():
    return {"message": "RAG API is running"}

bm25_retriever = get_bm25_retriever()
search_tool = partial(search_knowledge_base, bm25_retriever=get_bm25_retriever())

class ChatRequest(BaseModel):
    question: str
    
@app.post("/chat")
def chat(request: ChatRequest):
    try:
        answer = generate_answer(
            question=request.question,
            search_tool=search_tool
        )

        return {"answer": answer}

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
