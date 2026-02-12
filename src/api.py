from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from src.analyzer import analyze_whale_activity
from typing import List
import traceback

app = FastAPI(title="Crypto Whale Tracker")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


class Transaction(BaseModel):
    hash: str = ""
    from_address: str = ""
    to_address: str = ""
    value_usd: float = 0
    token: str = ""
    timestamp: str = ""
    tx_type: str = ""


class WhaleRequest(BaseModel):
    transactions: List[Transaction]
    token_context: str = ""


@app.post("/analyze")
async def analyze(req: WhaleRequest):
    if not req.transactions:
        raise HTTPException(400, "At least one transaction required")
    txs = [t.model_dump() for t in req.transactions]
    try:
        return analyze_whale_activity(txs, req.token_context)
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(500, str(e))


@app.get("/health")
def health():
    return {"status": "ok"}


app.mount("/", StaticFiles(directory="frontend", html=True), name="static")
