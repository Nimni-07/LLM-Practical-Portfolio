
import os
import fitz
import ollama
import chromadb
from langchain_text_splitters import RecursiveCharacterTextSplitter

PDF_FOLDER = "documents"
DB_FOLDER = "chroma_db"

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=150
)

client = chromadb.PersistentClient(path=DB_FOLDER)

collection = client.get_or_create_collection(
    name="university_docs"
)

pdf_files = [
    f for f in os.listdir(PDF_FOLDER)
    if f.lower().endswith(".pdf")
]

if not pdf_files:
    print("No PDF files found in documents folder.")
else:
    for pdf_file in pdf_files:
        pdf_path = os.path.join(PDF_FOLDER, pdf_file)
        doc = fitz.open(pdf_path)

        for page_number, page in enumerate(doc):
            text = page.get_text()

            chunks = splitter.split_text(text)

            for i, chunk in enumerate(chunks):
                embedding = ollama.embeddings(
                    model="qwen3-embedding:0.6b",
                    prompt=chunk
                )["embedding"]

                collection.upsert(
                    ids=[f"{pdf_file}_{page_number}_{i}"],
                    documents=[chunk],
                    embeddings=[embedding],
                    metadatas=[{
                        "source": pdf_file,
                        "page": page_number + 1
                    }]
                )

        print(f"Processed: {pdf_file}")

    print("PDF ingestion completed!")
    print("Total chunks:", collection.count())
