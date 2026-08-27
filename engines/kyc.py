# ============================================================
# MOTOR DE KYC — Estado de verificación
# ============================================================
import os
import requests
from fastapi import APIRouter
from .storage import guardar_dato, obtener_dato

router = APIRouter()
OPENNODE_API_KEY = os.getenv("OPENNODE_API_KEY")
OPENNODE_URL = "https://api.opennode.com/v1/kyc"

@router.get("/estado")
async def estado_kyc():
    try:
        headers = {"Authorization": OPENNODE_API_KEY, "Content-Type": "application/json"}
        resp = requests.get(OPENNODE_URL, headers=headers)
        resp.raise_for_status()
        data = resp.json()
        status = data.get("data", {}).get("status", "desconocido")
        guardar_dato("kyc", {"estado": status, "actualizado": str(datetime.now())})
        return {"estado": status}
    except:
        almacenado = obtener_dato("kyc")
        return almacenado if almacenado else {"estado": "desconocido"}
