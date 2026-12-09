# RAG From Scratch

A document-based Retrieval-Augmented Generation (RAG) application built to understand and implement the core components of a RAG pipeline from scratch, with minimal reliance on high-level frameworks.

## Overview

This project explores how RAG systems work internally, from processing documents to retrieving relevant information and generating context-aware answers using an LLM.

The goal is to build a practical understanding of each stage rather than relying entirely on pre-built abstractions.

## Features

- **Document Ingestion:** Extract text from PDF documents.
- **Text Processing:** Clean documents and split content into manageable chunks with configurable overlap.
- **Embedding Generation:** Generate semantic embeddings using Sentence Transformers.
- **Vector Storage:** Store and search document embeddings using ChromaDB.
- **Hybrid Retrieval:** Combine dense vector search and BM25 keyword search.
- **Relevance Ranking:** Use Reciprocal Rank Fusion (RRF) to combine retrieval results.
- **Context Building:** Select relevant chunks while considering the context token limit.
- **LLM Integration:** Generate context-aware responses using the Groq API.
- **Conditional Retrieval:** Handle general conversations separately from document-specific questions.

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python |
| Embeddings | Sentence Transformers |
| Vector Database | ChromaDB |
| Keyword Search | BM25 |
| Retrieval | Hybrid Search + RRF |
| LLM | Groq API |
| PDF Processing | PyMuPDF |
| Testing | Pytest |
| Backend | FastAPI |


## RAG Pipeline

1. **Ingestion:** Load and extract text from PDF documents.
2. **Cleaning:** Remove unnecessary content and normalize extracted text.
3. **Chunking:** Split documents into smaller chunks with overlapping content.
4. **Embedding:** Convert chunks into numerical vector representations.
5. **Storage:** Store embeddings and metadata in ChromaDB.
6. **Retrieval:** Retrieve relevant chunks using dense vector search and BM25.
7. **Fusion:** Combine rankings using Reciprocal Rank Fusion.
8. **Context Building:** Prepare relevant retrieved content within the token budget.
9. **Generation:** Pass the context and user question to the LLM to generate an answer.

## Hybrid Retrieval

The system combines two retrieval approaches:

- **Dense Retrieval:** Finds semantically similar content using vector embeddings.
- **Sparse Retrieval:** Uses BM25 to find keyword-based matches.

Reciprocal Rank Fusion combines both ranked result lists to improve retrieval relevance.

## Learning Goals

- Understand the internal working of RAG systems.
- Implement document ingestion and chunking.
- Understand embeddings and vector similarity.
- Explore dense, sparse, and hybrid retrieval.
- Improve retrieval quality through ranking techniques.
- Manage context windows and token limits.
- Integrate LLMs for context-aware answer generation.
- Understand the interaction between backend APIs and frontend applications.

## Development Approach

The core RAG pipeline is implemented manually before introducing higher-level frameworks such as LangChain.

This approach helps build a deeper understanding of retrieval, embeddings, context management, and LLM integration.

## Project Status

Actively developing and improving the system as part of my hands-on learning journey in Generative AI and RAG architecture.
