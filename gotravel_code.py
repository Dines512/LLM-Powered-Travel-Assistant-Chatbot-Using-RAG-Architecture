import os
import numpy as np
import faiss
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer
from langchain_google_genai import ChatGoogleGenerativeAI
import google.generativeai as genai

#Load API Key
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
genai.configure(api_key=GOOGLE_API_KEY)

#Initialize Models
embed_model = SentenceTransformer("all-MiniLM-L6-v2")
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", google_api_key=GOOGLE_API_KEY)


#STEP 1: Load Document
def load_document(file_path):
    """Read the raw text from the .txt document."""
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
    return text


#STEP 2: Chunk the Document
def chunk_document(text, chunk_size=300, overlap=50):
    """Split the document text into overlapping chunks."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks


#STEP 3: Convert Chunks to Vectors and Store in Vector Database
def build_vector_database(chunks):
    """Embed each chunk and store all vectors in a FAISS index."""
    chunk_vectors = embed_model.encode(chunks)
    dimension = chunk_vectors.shape[1]

    # Create FAISS index (vector database)
    vector_db = faiss.IndexFlatL2(dimension)
    vector_db.add(chunk_vectors)

    return vector_db


#STEP 4: Convert User Query to Vector
def embed_user_query(user_query):
    """Convert the user query into a vector."""
    query_vector = embed_model.encode([user_query])
    return query_vector


#STEP 5: Retrieve Relevant Chunks from Vector Database
def retrieve_relevant_chunks(query_vector, vector_db, chunks, top_k=3):
    """Search the vector database and return the most relevant chunks."""
    distances, indices = vector_db.search(query_vector, k=top_k)
    relevant_chunks = [chunks[i] for i in indices[0]]
    return relevant_chunks


#STEP 6: Build Context Window and Get LLM Response
def generate_response(user_query, relevant_chunks):
    """Put retrieved chunks + user query into a context window, send to LLM."""
    context = "\n".join(relevant_chunks)

    context_window = f"""You are a helpful travel assistant. Use the following context to answer the user's question accurately.

Context:
{context}

Question:
{user_query}

Answer:"""

    response = llm.invoke(context_window)
    return response.content


#Public API: called by app.py
def load_and_index_document(file_path):
    #DOCUMENT SIDE: load → chunk → embed → store in vector DB
    text = load_document(file_path)           # Step 1
    chunks = chunk_document(text)             # Step 2
    vector_db = build_vector_database(chunks) # Step 3
    return vector_db, chunks


def get_rag_response(user_query, vector_db, chunks):
    #QUERY SIDE: embed query → retrieve → generate response
    query_vector = embed_user_query(user_query)                        # Step 4
    relevant_chunks = retrieve_relevant_chunks(query_vector, vector_db, chunks)  # Step 5
    response = generate_response(user_query, relevant_chunks)          # Step 6
    return response