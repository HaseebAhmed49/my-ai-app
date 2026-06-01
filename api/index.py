from fastapi import FastAPI
from pydantic import BaseModel
import anthropic

app = FastAPI()

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def root():
    return {"status": "ok"}

@app.post("/chat")
def chat(req: ChatRequest):
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1024,
        messages=[{"role": "user", "content": req.message}]
    )
    return {"reply": response.content[0].text}

from mangum import Mangum
handler = Mangum(app)   # Vercel calls this as the entry point