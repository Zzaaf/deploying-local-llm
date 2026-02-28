from fastapi import FastAPI
from pydantic import BaseModel
import requests
import uvicorn

app = FastAPI()
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "gemma3:1b"

class PromptRequest(BaseModel):
    prompt: str

@app.post("/v1/completions")
async def generate_text(request: PromptRequest):
    payload = {"model": MODEL_NAME, "prompt": request.prompt, "stream": False}
    response = requests.post(OLLAMA_URL, json=payload)
    return {"response": response.json().get("response", "")}


if __name__ == "__main__":
    uvicorn.run("server:app", host="0.0.0.0", port=8000, reload=True)