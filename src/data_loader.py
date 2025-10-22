from pathlib import Path
from typing import List, Any
from langchain_community.document_loaders import PyMuPDFLoader, TextLoader, CSVLoader
from langchain_community.document_loaders import Docx2txtLoader
from langchain_community.document_loaders.excel import UnstructuredExcelLoader
from langchain_community.document_loaders import JSONLoader


def load_all_documents(data_dir: str) -> List[Any]:
    """ Load all supported files from the data directory and convert to LangChain documents. 
        Supported formats: PDF, TXT, CSV, DOCX, XLSX, JSON
    """
    #Use project root data folder
    data_path = Path(data_dir).resolve()
    print(f"[DEBUG] Data path: {data_path}")
    documents =[]

    #pdf files
    pdf_files =list(data_path.glob('**/*.pdf'))
    print(f"[DEBUG] Found {len(pdf_files)} PDF files: {[str(f) for f in pdf_files]}")
    for pdf_file in pdf_files:
        #print(f"[DEBUG] Loading PDF file: {pdf_file}")
        try:
            loader = PyMuPDFLoader(str(pdf_file))
            loaded = loader.load()
            print(f"[DEBUG] Loaded {len(loaded)} PDF documents from {pdf_file}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[ERROR] Failed to load PDF {pdf_file}: {e}")
    
        
    #Text files
    text_files =list(data_path.glob('**/*.txt'))
    print(f"[DEBUG] Found {len(text_files)} TXT files: {[str(f) for f in text_files]}")
    for text_file in text_files:
        #print(f"[DEBUG] Loading TXT file: {text_file}")
        try:
            loader = TextLoader(str(text_file))
            loaded = loader.load()
            print(f"[DEBUG] Loaded {len(loaded)} TXT documents from {text_file}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[ERROR] Failed to load TXT {text_file}: {e}")
    


    #CSV files
    csv_files =list(data_path.glob('**/*.csv'))
    print(f"[DEBUG] Found {len(csv_files)} CSV files: {[str(f) for f in csv_files]}")
    for csv_file in csv_files:
        #print(f"[DEBUG] Loading CSV file: {csv_file}")
        try:
            loader = CSVLoader(str(csv_file))
            loaded = loader.load()
            print(f"[DEBUG] Loaded {len(loaded)} CSV documents from {csv_file}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[ERROR] Failed to load CSV {csv_file}: {e}")


    # DOCX files
    docx_files = list(data_path.glob('**/*.docx'))
    print(f"[DEBUG] Found {len(docx_files)} DOCX files: {[str(f) for f in docx_files]}")
    for docx_file in docx_files:
        #print(f"[DEBUG] Loading DOCX file: {docx_file}")
        try:
            loader = Docx2txtLoader(str(docx_file))
            loaded = loader.load()
            print(f"[DEBUG] Loaded {len(loaded)} DOCX documents from {docx_file}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[ERROR] Failed to load DOCX {docx_file}: {e}")

    # XLSX files (Excel)
    excel_files = list(data_path.glob('**/*.xlsx'))
    print(f"[DEBUG] Found {len(excel_files)} XLSX files: {[str(f) for f in excel_files]}")
    for excel_file in excel_files:
        #print(f"[DEBUG] Loading XLSX file: {excel_file}")
        try:
            loader = UnstructuredExcelLoader(str(excel_file))
            loaded = loader.load()
            print(f"[DEBUG] Loaded {len(loaded)} XLSX documents from {excel_file}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[ERROR] Failed to load XLSX {excel_file}: {e}")

    # JSON files
    # Note: JSONLoader needs a jq schema. A simple '.' schema loads the whole file.
    # You may need to adjust this based on your JSON structure.
    json_files = list(data_path.glob('**/*.json'))
    print(f"[DEBUG] Found {len(json_files)} JSON files: {[str(f) for f in json_files]}")
    for json_file in json_files:
        # print(f"[DEBUG] Loading JSON file: {json_file}")
        try:
            loader = JSONLoader(
                file_path=str(json_file),
                jq_schema='.', # Loads the entire JSON content
                text_content=False # Set to True if you want raw text instead of structured JSON
            )
            loaded = loader.load()
            print(f"[DEBUG] Loaded {len(loaded)} JSON documents from {json_file}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[ERROR] Failed to load JSON {json_file}: {e}")

    # The final return statement should be at the end of the function
    print(f"[DEBUG] Total documents loaded: {len(documents)}")
    return documents
    