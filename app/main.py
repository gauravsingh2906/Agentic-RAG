from fastapi import FastAPI

from app import db

app = FastAPI(title="arXiv agentic RAG")

@app.get("/health")
def health():
    with db.connect() as conn:
         conn.execute("SELECT 1")
    return {"postgres":"ok"}