from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document
import os
import pandas as pd
import pdfplumber

db_location = "./chroma_db"
pdf_path = "./example.pdf" #PDF file name
collection_name = "example"
chunk_size = 100
overlap = 2

embeddings = OllamaEmbeddings(model="mxbai-embed-large:335m");
addDocument = not os.path.exists(db_location)

def extract_text_from_pdf(pdf_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text

def chunk_text(text, chunk_size, overlap):
    chunks = []
    start=0
    text_length = len(text)
    while start < text_length:
        end = min(text_length, start + chunk_size)
        chunks.append(text[start:end])
        start += chunk_size - overlap   
    return chunks

if addDocument:
    documents = []
    ids = []
    print(f"Extracting text from PDF...")
    raw_text  = extract_text_from_pdf(pdf_path)
    print("Chunking text...")
    text_chunks = chunk_text(raw_text, chunk_size, overlap)
    for i, chunk in enumerate(text_chunks):
        doc = Document(
            page_content=chunk,
            metadata={"source": pdf_path, "chunk_index": i},
            id=str(i)
        )
        documents.append(doc)
        ids.append(str(i))
    print(f"Total chunks created: {len(documents)}")

vector_store = Chroma(
    collection_name=collection_name,
    persist_directory=db_location,
    embedding_function=embeddings
)

if addDocument:
    print("Adding documents to vector store...")
    vector_store.add_documents(documents=documents, ids=ids)
    print("Documents added and embeddings created.")

retriever = vector_store.as_retriever(search_kwargs={"k": 5})

print("Setup complete. You can now use `retriever` to perform similarity search.")
