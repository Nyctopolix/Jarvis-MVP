[README.md](https://github.com/user-attachments/files/22232407/README.md)
# Jarvis MVP — FastAPI + Electron + Ollama (Local)

## Overview

This is a minimal starter project for a local "Jarvis"-style assistant.
- Backend: FastAPI (Python) — provides endpoints and session-based memory.
- Frontend: Electron — simple desktop UI that talks to backend.
- LLM: Ollama (local) — the backend sends prompts to a local Ollama server.

## Usage (quick)

1. Install and run Ollama (https://ollama.com) and pull a model, e.g.:

    ollama pull llama3
    ollama serve

2. Start backend:

    cd /mnt/data/jarvis_mvp/backend
    python3 -m venv venv
    source venv/bin/activate   # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn main:app --reload --port 8000

3. Start frontend (Electron):

    cd /mnt/data/jarvis_mvp/frontend
    npm install
    npm start

4. In the Electron app: Click "New Session", type messages, and chat.

## Notes
- Ollama must be running locally at http://localhost:11434 for the backend to call it.
- memory.json stores sessions and messages. It's a simple JSON store for the MVP.
- Replace model name in backend/llm_client.py if you use a different Ollama model.

## License
MIT
