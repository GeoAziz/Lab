from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Q(BaseModel):
    q: str

@app.post("/ask")
def ask(q: Q):
    return {"answer": "Quick echo: " + q.q}
