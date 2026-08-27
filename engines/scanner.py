# ============================================================
# MOTOR DE ESCÁNER — Vulnerabilidades y dependencias
# ============================================================
import subprocess
import json
from fastapi import APIRouter, HTTPException

router = APIRouter()

@router.post("/dependencias")
async def escanear_dependencias(ruta_requirements: str):
    try:
        result = subprocess.run(["safety", "check", "-r", ruta_requirements, "--json"], capture_output=True, text=True)
        if result.returncode != 0:
            data = json.loads(result.stdout)
            return {"estado": "vulnerabilidades_encontradas", "reporte": data}
        return {"estado": "limpio"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/codigo")
async def escanear_codigo(ruta_proyecto: str):
    try:
        result = subprocess.run(["bandit", "-r", ruta_proyecto, "-f", "json"], capture_output=True, text=True)
        data = json.loads(result.stdout)
        return {"estado": "completado", "reporte": data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
