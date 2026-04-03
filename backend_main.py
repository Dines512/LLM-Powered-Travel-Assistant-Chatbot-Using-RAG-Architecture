from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from gotravel_code import load_and_index_document, get_rag_response
import os

app = FastAPI(title="GoTravel API", version="1.0.0")

# Allow Streamlit to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variables for document data
vector_db = None
chunks = None
document_loaded = False

@app.on_event("startup")
async def startup_event():
    """Load document when server starts"""
    global vector_db, chunks, document_loaded
    try:
        doc_path = "Text_document.txt"
        if os.path.exists(doc_path):
            print("📄 Loading document...")
            vector_db, chunks = load_and_index_document(doc_path)
            document_loaded = True
            print("✓ Document loaded successfully!")
        else:
            print("⚠️ Text_document.txt not found")
            document_loaded = False
    except Exception as e:
        print(f"❌ Error loading document: {e}")
        document_loaded = False

# Request model
class ChatRequest(BaseModel):
    message: str

# Chat endpoint
@app.post("/chat")
async def chat(request: ChatRequest):
    """Process user query and return AI response"""
    global vector_db, chunks, document_loaded
    
    if not document_loaded or vector_db is None:
        return {
            "error": "Document is still loading or not available",
            "response": "Sorry, the travel guide is still loading. Please wait a moment and try again."
        }
    
    try:
        response = get_rag_response(
            request.message,
            vector_db,
            chunks
        )
        return {"response": response}
    except Exception as e:
        return {
            "error": str(e),
            "response": f"Error processing query: {str(e)}"
        }

# Health check endpoint
@app.get("/health")
async def health():
    """Check if backend is running and document is loaded"""
    return {
        "status": "ok",
        "document_loaded": document_loaded,
        "message": "GoTravel API is running"
    }

# Info endpoint
@app.get("/info")
async def info():
    """Get API information"""
    return {
        "name": "GoTravel API",
        "version": "1.0.0",
        "endpoints": {
            "POST /chat": "Send a travel question",
            "GET /health": "Check API status",
            "GET /info": "Get API information"
        }
    }

if __name__ == "__main__":
    import uvicorn
    print("🚀 Starting GoTravel API...")
    print("📍 Server running at: http://0.0.0.0:8000")
    print("📖 API docs at: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000)
