# News App RAG Bot

An AI-powered Retrieval-Augmented Generation (RAG) system designed to answer questions based on a specific news dataset in PDF format. Built with FastAPI, LangChain, and Google Gemini 2.0 Flash.

## 🚀 Features

*   **PDF Data Extraction**: Custom logic to parse text and specifically extract "News Category" tables from PDFs.
*   **Vector Search**: Uses **ChromaDB** and **Google Generative AI Embeddings** for semantic search.
*   **LLM Integration**: powered by **Google Gemini 2.0 Flash** for high-quality, context-aware answers.
*   **FastAPI Backend**: Provides a robust REST API endpoint (`/news_query`) for handling user queries.
*   **Precision**: Implements "MMR" (Maximal Marginal Relevance) retrieval to reduce redundancy and ensure diverse context.

## 🛠️ Tech Stack

*   **Language**: Python 3.x
*   **Framework**: FastAPI
*   **AI/LLM**: Google Gemini 2.0 Flash (via `langchain-google-genai`)
*   **Vector Querying**: ChromaDB, LangChain
*   **Processing**: PyMuPDF (fitz)

## 📋 Prerequisites

*   Python 3.8+
*   A Google Cloud Project with a Generative AI API Key.
