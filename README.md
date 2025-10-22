# Document Question Answering System with RAG

A Retrieval-Augmented Generation (RAG) system that allows users to ask questions about their documents and get AI-generated answers based on the document content.

## Overview
This system implements a document Q&A solution using RAG (Retrieval Augmented Generation) architecture. It combines the power of document retrieval with language models to provide accurate answers based on your document content.

## Project Structure
```
RAG_Systems/
|__ data/             # upload your documents in specific folders
|   ├── pdf     
│   ├── csv     
│   ├── text_files            
│
├── notebook/
│   ├── document.ipynb     
│   ├── pdf_loader.ipynb     
│   ├── typesense.ipynb         
|
├── src/
│   ├── data_loader.py     # Document loading and preprocessing
│   ├── embeddings.py      # Document embedding generation
│   ├── search.py          # Search and retrieval logic  
│   └── vectorstore.py     # FAISS vector store management
├── application.py         # Main application logic
├── app.py                # Streamlit web interface
├── requirements.txt      # Project dependencies
└── README.md
MAKE A .env FILE WITH YOUR GROQ_API_KEY
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/Viplove0114/RAG_Systems.git
cd RAG_Systems
```

2. Create and activate a virtual environment (recommended):
```bash
python -m venv venv
.\venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Dependencies
```
faiss-cpu==1.7.4
langchain==0.0.325
langchain-community==0.0.8
langchain-core==0.1.1
PyPDF2==3.0.1
sentence-transformers==2.2.2
streamlit==1.28.0
torch==2.1.0
transformers==4.34.1
```

## Usage

1. Place your documents in the `data` directory.

2. Start the Streamlit web interface:
```bash
streamlit run app.py
```

3. Open your browser and navigate to http://localhost:8501

4. Enter your question in the text input field and adjust the number of documents to consider using the slider

5. Click "Search" to get AI-generated answers based on your documents

## Features

- PDF, TEXT, CSV, DOCX, XLSX, JSON document processing and text extraction
- Efficient vector similarity search with FAISS
- Context-aware answer generation
- User-friendly web interface
- Configurable document retrieval
- Fast response times

## Contributing

Contributions are welcome! Please feel free to submit issues and pull requests.

## License

This project is licensed under the MIT License.