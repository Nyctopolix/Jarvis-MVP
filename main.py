from fastapi import FastAPI
from pydantic import BaseModel
from llm_client import OllamaClient
import memory

app = FastAPI()
ollama = OllamaClient(model="llama3")  # change model name as needed

class ChatRequest(BaseModel):
    session_id: str | None = None
    message: str

@app.get("/api/hello")
def read_root():
    return {"message": "Hello from FastAPI + Ollama + Multi-Session Memory!"}

@app.post("/api/new_session")
def new_session():
    session_id = memory.create_session()
    return {"session_id": session_id}

@app.post("/api/chat")
def chat(req: ChatRequest):
    # If session_id not provided, create one
    if not req.session_id:
        session_id = memory.create_session()
    else:
        session_id = req.session_id

    # Save user message
    memory.add_message(session_id, "user", req.message)

    # Load conversation history
    history = memory.get_history(session_id)

    # Build prompt
    prompt = "\n".join([f"{m['role'].capitalize()}: {m['content']}" for m in history])

    # Get AI reply
    reply = ollama.chat(prompt)

    # Save assistant reply
    memory.add_message(session_id, "assistant", reply)

    return {"response": reply, "history": history, "session_id": session_id}

@app.post("/api/clear")
def clear_chat(payload: dict):
    session_id = payload.get("session_id")
    if not session_id:
        return {"message": "session_id required"}
    memory.clear_session(session_id)
    return {"message": f"Chat history cleared for session {session_id}"}
