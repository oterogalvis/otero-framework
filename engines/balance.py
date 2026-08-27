# ============================================================
# MOTOR DE SALDO — OpenNode
# ============================================================
import os
import requests
from fastapi import APIRouter

router = APIRouter()
OPENNODE_API_KEY = os.getenv("OPENNODE_API_KEY")
OPENNODE_URL = "https://api.opennode.com/v1/balance"

@router.get("/")
async def saldo():
    headers = {"Authorization": OPENNODE_API_KEY, "Content-Type": "application/json"}
    resp = requests.get(OPENNODE_URL, headers=headers)
    resp.raise_for_status()
    data = resp.json()
    return {"btc": data.get("data", {}).get("btc", 0), "usd": data.get("data", {}).get("usd", 0)}
