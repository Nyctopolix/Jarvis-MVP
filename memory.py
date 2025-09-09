import json
import uuid
from pathlib import Path

MEMORY_FILE = Path(__file__).parent / "memory.json"

def load_all():
    if MEMORY_FILE.exists():
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except Exception:
                return {}
    return {}

def save_all(data):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def create_session():
    sessions = load_all()
    session_id = str(uuid.uuid4())
    sessions[session_id] = []
    save_all(sessions)
    return session_id

def add_message(session_id, role, content):
    sessions = load_all()
    if session_id not in sessions:
        sessions[session_id] = []
    sessions[session_id].append({"role": role, "content": content})
    save_all(sessions)
    return sessions[session_id]

def get_history(session_id):
    sessions = load_all()
    return sessions.get(session_id, [])

def clear_session(session_id):
    sessions = load_all()
    sessions[session_id] = []
    save_all(sessions)
    return []
