# ============================================================
# MOTOR DE WEBHOOKS — OpenNode
# ============================================================
import os
import httpx
from fastapi import APIRouter, Request, BackgroundTasks, HTTPException
from .storage import obtener_dato, guardar_dato
from datetime import datetime

router = APIRouter()
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")

async def generar_resumen(temp_key, texto):
    try:
        async with httpx.AsyncClient() as client:
            resp = await client.post(
                OLLAMA_URL,
                json={
                    "model": "llama3",
                    "prompt": f"Resume este texto en 3 puntos clave en español:\n\n{texto}",
                    "stream": False,
                    "max_tokens": 150,
                },
                timeout=30.0,
            )
            data = resp.json()
            resumen = data.get("response", "No se pudo generar el resumen.")
            guardar_dato(temp_key, {"texto": texto, "resumen": resumen, "estado": "completado"})
    except Exception as e:
        guardar_dato(temp_key, {"texto": texto, "error": str(e), "estado": "fallido"})

@router.post("/")
async def webhook(request: Request, background_tasks: BackgroundTasks):
    data = await request.json()
    charge = data.get("data", {})
    status = charge.get("status")
    if status == "paid":
        metadata = charge.get("metadata", {})
        temp_key = metadata.get("temp_key")
        if temp_key:
            stored = obtener_dato(temp_key)
            if stored and stored.get("estado") == "pendiente":
                texto = stored.get("texto")
                background_tasks.add_task(generar_resumen, temp_key, texto)
                guardar_dato(temp_key, {"texto": texto, "estado": "procesando"})
    return {"estado": "ok"}
