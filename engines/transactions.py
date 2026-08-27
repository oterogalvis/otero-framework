# ============================================================
# MOTOR DE TRANSACCIONES — OpenNode
# ============================================================
import os
import requests
from fastapi import APIRouter

router = APIRouter()
OPENNODE_API_KEY = os.getenv("OPENNODE_API_KEY")
OPENNODE_URL = "https://api.opennode.com/v1/transactions"

@router.get("/")
async def listar_transacciones(limite: int = 20):
    headers = {"Authorization": OPENNODE_API_KEY, "Content-Type": "application/json"}
    resp = requests.get(f"{OPENNODE_URL}?limit={limite}", headers=headers)
    resp.raise_for_status()
    return resp.json().get("data", [])
