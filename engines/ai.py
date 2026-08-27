# ============================================================
# MOTOR DE IA — Llama 3 vía Ollama
# ============================================================
import os
import httpx
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()
OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")

class ResumenRequest(BaseModel):
    texto: str
    max_tokens: int = 150

@router.post("/resumir")
async def resumir(req: ResumenRequest):
    try:
        async with httpx.AsyncClient() as client:
            resp = await client.post(
                OLLAMA_URL,
                json={
                    "model": "llama3",
                    "prompt": f"Resume este texto en 3 puntos clave en español:\n\n{req.texto}",
                    "stream": False,
                    "max_tokens": req.max_tokens,
                },
                timeout=30.0,
            )
            data = resp.json()
            return {"resumen": data.get("response", "No se pudo generar el resumen.")}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
