import os
import pdfplumber
import chromadb
from sentence_transformers import SentenceTransformer

PDF_PATH = "corporate_docs/jpmorgan/jpmorgan_10k_2025.pdf"
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150

def extract_text_from_pdf(pdf_path):
    print("Extracting text from PDF... (this may take a minute for 410 pages)")
    full_text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text()
            if text:
                full_text += text + "\n"
            page.flush_cache()  # release pdfplumber's internal per-page cache
            if (i + 1) % 50 == 0:
                print(f"  Processed {i + 1} pages...")
    return full_text


def chunk_text(text, chunk_size=CHUNK_SIZE, overlap=CHUNK_OVERLAP):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap  # move forward, but overlap with previous chunk
    return chunks


def build_vector_store(chunks, collection_name="jpmorgan_10k"):
    print(f"Embedding {len(chunks)} chunks...")
    model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = model.encode(chunks, show_progress_bar=True)

    client = chromadb.PersistentClient(path="./chroma_db")
    collection = client.get_or_create_collection(name=collection_name)

    ids = [f"chunk_{i}" for i in range(len(chunks))]
    collection.add(
        ids=ids,
        embeddings=embeddings.tolist(),
        documents=chunks
    )
    print(f"Stored {len(chunks)} chunks in vector database.")
    return collection


if __name__ == "__main__":
    text = extract_text_from_pdf(PDF_PATH)
    print(f"Total extracted text length: {len(text)} characters")

    chunks = chunk_text(text)
    print(f"Split into {len(chunks)} chunks")

    build_vector_store(chunks)