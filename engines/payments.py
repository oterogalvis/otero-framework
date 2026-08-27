# ============================================================
# MOTOR DE PAGOS — OpenNode (Bitcoin/Lightning)
# ============================================================
import os
import requests
import uuid
from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel
from .storage import guardar_dato, obtener_dato

router = APIRouter()
OPENNODE_API_KEY = os.getenv("OPENNODE_API_KEY")
OPENNODE_URL = "https://api.opennode.com/v1/charges"
PRICE_SATS = int(os.getenv("PRICE_SATS", "1000"))

class CargoRequest(BaseModel):
    texto: str
    cantidad_sats: int = PRICE_SATS
    descripcion: str = "QuickSum AI — Resumen"

@router.post("/crear-cargo")
async def crear_cargo(req: CargoRequest, request: Request):
    try:
        temp_key = str(uuid.uuid4())
        guardar_dato(temp_key, {"texto": req.texto, "estado": "pendiente"})
        payload = {
            "amount": req.cantidad_sats,
            "currency": "BTC",
            "description": req.descripcion,
            "metadata": {"temp_key": temp_key},
            "callback_url": str(request.url_for("webhook")),
            "success_url": str(request.url_for("exito")),
            "cancel_url": str(request.url_for("home")),
        }
        headers = {"Authorization": OPENNODE_API_KEY, "Content-Type": "application/json"}
        resp = requests.post(OPENNODE_URL, json=payload, headers=headers)
        resp.raise_for_status()
        data = resp.json()
        return {"checkout_url": data["data"]["checkout_url"], "temp_key": temp_key}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
