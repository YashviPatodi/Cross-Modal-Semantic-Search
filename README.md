# Cross-Modal Semantic Search Engine

AI-Powered Multi-Format Retrieval System (RAG Architecture)

A production-style semantic search platform that enables context-aware retrieval across PDFs, images, audio, video, and text files using vector embeddings and similarity search.

Unlike traditional keyword-based systems, this platform retrieves information based on semantic meaning and contextual similarity.

---

## Demo

https://github.com/YashviPatodi/Cross-Modal-Semantic-Search/blob/main/demo/CMSS_YP.mp4

## Project Overview

This system allows users to:

* Upload PDFs, images, audio recordings, video files, or text documents
* Extract textual content using OCR and speech-to-text
* Convert text into semantic embeddings
* Perform fast similarity search using FAISS
* Filter results by source document
* Optionally generate AI-powered summaries using a Retrieval-Augmented Generation (RAG) pipeline

The system is modular, persistent, and optimized for efficient retrieval across multi-format datasets.

---

## Architecture Overview

Upload → Text Extraction → Chunking → Embedding Generation → FAISS Indexing → Semantic Search → Optional LLM Summary

### Core Components

* Streamlit – User interface and orchestration
* Sentence Transformers (all-MiniLM-L6-v2) – 384-dimensional embedding generation
* FAISS (IndexFlatIP) – High-speed cosine similarity search
* Pytesseract – Optical Character Recognition for images
* Whisper – Audio and video transcription
* Lightweight LLM – Optional query-aware summarization

---

## Technology Stack

* Python
* Streamlit
* Sentence-Transformers
* FAISS
* Whisper
* Pytesseract
* NumPy

---

## Key Features

* Multi-modal document ingestion (PDF, image, audio, video, text)
* Semantic vector search using cosine similarity
* Persistent FAISS indexing
* Source-level filtering
* Modular architecture
* Optional AI-generated summarization
* Efficient chunk-based processing

---

## How It Works

1. Uploaded files are converted into text using OCR (images) and speech-to-text (audio/video).
2. Text is divided into manageable chunks for better retrieval granularity.
3. Each chunk is transformed into a 384-dimensional embedding using a Sentence Transformer model.
4. Embeddings are normalized and indexed using FAISS (IndexFlatIP) for cosine similarity search.
5. User queries are embedded and matched against the vector index to retrieve top-k relevant results.
6. Optionally, retrieved content is passed to a language model for summarization (RAG-based workflow).

---

## Author

Yashvi Patodi
AI and Machine Learning

This is already strong. We can now make it exceptional.
