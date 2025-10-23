from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel

app = FastAPI(title="DevMahnX AI Labs API",
             description="AI automations for small businesses & creators",
             version="1.0.0")

class Q(BaseModel):
    q: str

@app.get("/")
async def root():
    return {
        "message": "Welcome to DevMahnX AI Labs API",
        "endpoints": {
            "docs": "/docs",
            "ask": "/ask (POST)"
        },
        "description": "Use /docs for interactive API documentation"
    }

@app.post("/ask")
def ask(q: Q):
    return {"answer": "Quick echo: " + q.q}
