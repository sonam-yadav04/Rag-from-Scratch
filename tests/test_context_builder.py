from app.ingestion.models import Chunk
from app.generation.context_builder import build_context

def test_build_context():
    chunks = [
            Chunk (
              text="Python is a programming language.",
              source="python.pdf",
              page=1,
              chunk_index=0
            ),
            Chunk (
               text="Python is an object-oriented programming language.",
               source="python.pdf",
               page=2,
               chunk_index=1
           )
    ]
    context, selected = build_context(
        chunks,
        max_tokens=1500
    )   
    
    assert isinstance(context, str)
    assert len(selected) == 2
    assert "Python is a programming language." in context
    assert "Python is an object-oriented programming language." in context
    assert "python.pdf" in context