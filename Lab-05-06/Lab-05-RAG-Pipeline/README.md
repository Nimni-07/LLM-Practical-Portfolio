
# Lab 05 – RAG Pipeline

## Overview

This project implements a Retrieval-Augmented Generation (RAG) system using Large Language Models (LLMs).

The system allows users to ask questions about PDF documents and receive answers based on retrieved document content. Users can also upload their own PDF files and ask questions about them.

## Technologies Used

- Python
- LangChain
- ChromaDB
- Ollama
- Streamlit
- Sentence Transformers
- PyMuPDF

## Models Used

- LLM: Llama 3.2 3B
- Embedding Model: Qwen3 Embedding 0.6B

## Main Features

- PDF document loading and text extraction
- Text chunking
- Text embedding generation
- ChromaDB vector storage
- Semantic document retrieval
- LLM-based question answering
- Multiple PDF document support
- User PDF upload functionality
- Interactive Streamlit chatbot

## Project Structure

- `src/` – Python source code modules
- `notebooks/` – Practical notebooks
- `screenshots/` – Project screenshots
- `app.py` – Streamlit application
- `requirements.txt` – Project dependencies

## How to Run

1. Create and activate the Python virtual environment.
2. Install the required dependencies:

   `pip install -r requirements.txt`

3. Start the Ollama service and ensure the required models are available.
4. Start the Streamlit application:

   `streamlit run app.py`

## Status

Completed – Lab Sheet 05 RAG Pipeline Practical.
