from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
import anthropic
from openai import OpenAI

app = FastAPI()

client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from env

class ChatRequest(BaseModel):
    message: str

# @app.get("/")
# def root():
#     return {"status": "ok"}

@app.get("/", response_class=HTMLResponse)
def instant():
    client = OpenAI()
    message = """
You are on a website that has just been deployed to production for the first time!
Please reply with an enthusiastic announcement to welcome visitors to the site, explaining that it is live on production for the first time!
"""
    messages = [{"role": "user", "content": message}]
    response = client.chat.completions.create(model="gpt-5-nano", messages=messages)
    reply = response.choices[0].message.content.replace("\n", "<br/>")
    html = f"<html><head><title>Live in an Instant!</title></head><body><p>{reply}</p></body></html>"
    return html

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