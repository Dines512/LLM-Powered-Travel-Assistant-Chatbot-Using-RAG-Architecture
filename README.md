# Travel Chatbot

A Streamlit + FastAPI travel Q&A app with Retrieval-Augmented Generation (RAG) using a local document source (`Text_document.txt`).

## Project Structure

- `backend_main.py`: FastAPI backend with `/chat`, `/health`, `/info` endpoints.
- `frontend_app.py`: Streamlit UI with health checks and user chat input.
- `gotravel_code.py`: RAG logic (document indexing, vector DB, model call).
- `Text_document.txt`: Source knowledge base text used for retrieval.
- `requirements.txt`: Python dependencies.

## Local Setup

1. Clone repo:
   ```bash
   git clone https://github.com/<username>/<repo>.git
   cd "Travel Chatbot"
   ```
2. Create a virtual env and install:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Start backend:
   ```bash
   uvicorn backend_main:app --reload --host 0.0.0.0 --port 8000
   ```
4. Start frontend:
   ```bash
   streamlit run frontend_app.py
   ```
5. Open `http://localhost:8501` and ask questions.

## Security

- Do not commit API keys or secrets.
- Use environment variables (`.env`) if needed and add `.env` in `.gitignore`.

## License

This project is open-source under the MIT License (see `LICENSE`).
# LLM-Powered-Travel-Assistant-Chatbot-Using-RAG-Architecture

<img width="1907" height="972" alt="Screenshot 2026-04-03 122319" src="https://github.com/user-attachments/assets/1f498609-d8a5-46b0-947b-e7781f97c564" />
