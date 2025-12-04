# RagBased-Ai-Teaching-Assistant
An AI-powered Teaching Assistant that can understand long educational videos and answer questions based on their content.
This project uses a RAG (Retrieval-Augmented Generation) pipeline to convert video lectures into searchable text chunks and generate accurate answers using an LLM such as GPT-5 or a local model.

🚀 Features

Converts video lectures → audio → timestamped transcripts using Whisper

Splits transcripts into meaningful chunks with metadata

Creates embeddings for each chunk using transformer models

Stores chunks in a vector database (FAISS/Chroma) for fast semantic search

Retrieves top-matching chunks for any student question

Uses an LLM to generate accurate, context-based answers

Optimized using Pandas and Joblib for faster data handling

Supports both local LLMs and GPT-5

📂 Project Workflow
1. Video → Audio Conversion

All videos are converted into mp3 format using FFMPEG so Whisper can process them.

2. Transcription with Whisper

Whisper generates text with timestamps, which helps maintain context.

3. Chunking the Transcript

The text is split into smaller, meaningful parts, each with:

Start time

End time

Video name

Segment index

4. Creating Embeddings

Each chunk is converted into embeddings (vector representations).

5. Vector Database

FAISS/Chroma is used to store embeddings for fast similarity search.

6. Retrieval

When a student asks a question:

The question is converted into an embedding

The system retrieves the most relevant chunks

The chunks become the “context” for the AI

7. Answer Generation

An LLM (local or GPT-5) uses the retrieved chunks to produce a clear, accurate answer.

🧪 Tech Stack

Python

Whisper (OpenAI)

FAISS / ChromaDB

Transformers (HuggingFace)

Pandas, NumPy

Joblib

Jupyter Notebook / Google Colab

GPT-based LLM (GPT-5 or local models)

📁 Directory Structure
📦 RAG-AI-Teaching-Assistant
 ├── data/
 │    ├── videos/
 │    ├── audio/
 │    ├── transcripts/
 │    ├── chunks/
 │    └── embeddings/
 ├── scripts/
 │    ├── video_to_audio.py
 │    ├── transcribe_whisper.py
 │    ├── chunk_creator.py
 │    ├── embedding_generator.py
 │    └── rag_pipeline.py
 ├── notebooks/
 │    └── model_testing.ipynb
 ├── README.md
 └── requirements.txt

🧠 How to Run the Project
1. Install Dependencies
pip install -r requirements.txt

2. Convert Videos to Audio
python scripts/video_to_audio.py

3. Generate Transcripts
python scripts/transcribe_whisper.py

4. Create Chunks
python scripts/chunk_creator.py

5. Create Embeddings
python scripts/embedding_generator.py

6. Run RAG Pipeline
python scripts/rag_pipeline.py

🎯 Use Cases

Educational video search

AI teacher for online courses

Automatic lecture summarization

Student learning assistants

Knowledge-based chatbots

📌 Future Improvements

Better semantic chunking methods

Support for multiple subjects and languages

UI for students to chat with the AI

Faster retrieval using optimized vector indexes
