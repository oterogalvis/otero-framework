# ============================================================
# MOTOR DE RETIROS — OpenNode
# ============================================================
import os
import requests
import uuid
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from .storage import guardar_dato
from datetime import datetime

router = APIRouter()
OPENNODE_API_KEY = os.getenv("OPENNODE_API_KEY")
OPENNODE_URL = "https://api.opennode.com/v1/payouts"

class RetiroRequest(BaseModel):
    monto_usd: float
    descripcion: str = "Retiro desde Otero"

@router.post("/solicitar")
async def solicitar_retiro(req: RetiroRequest):
    try:
        payload = {
            "amount": req.monto_usd,
            "currency": "USD",
            "description": req.descripcion,
        }
        headers = {"Authorization": OPENNODE_API_KEY, "Content-Type": "application/json"}
        resp = requests.post(OPENNODE_URL, json=payload, headers=headers)
        resp.raise_for_status()
        data = resp.json()
        retiro_id = str(uuid.uuid4())
        guardar_dato(retiro_id, {
            "monto_usd": req.monto_usd,
            "estado": "pendiente",
            "solicitado": datetime.now().isoformat()
        })
        return {"retiro_id": retiro_id, "estado": "pendiente", "monto_usd": req.monto_usd}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
