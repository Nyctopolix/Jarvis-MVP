import requests
import os

class OllamaClient:
    def __init__(self, base_url="http://localhost:11434/api/generate", model="llama3"):
        self.base_url = base_url
        self.model = model

    def chat(self, prompt: str) -> str:
        """Send prompt to Ollama local API. Returns assistant text or error string."""
        try:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "stream": False
            }
            resp = requests.post(self.base_url, json=payload, timeout=60)
            resp.raise_for_status()
            data = resp.json()
            # Ollama response structure may vary; attempt common fields
            if isinstance(data, dict):
                # Try a few keys
                if "response" in data:
                    return data.get("response") or ""
                if "text" in data:
                    return data.get("text") or ""
                # Some Ollama responses include list of generations
                if "generations" in data and isinstance(data["generations"], list):
                    gen = data["generations"][0]
                    if isinstance(gen, dict):
                        return gen.get("text", "")
            # fallback: return raw json as string
            return str(data)
        except Exception as e:
            return f"❌ Ollama error: {e}"
