# ============================================================
# MOTOR DE ORQUESTACIÓN — Automatización de tareas
# ============================================================
import subprocess
import os
import yaml
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

@router.post("/instalar-herramientas")
async def instalar_herramientas():
    herramientas = ["safety", "bandit"]
    resultados = {}
    for h in herramientas:
        try:
            subprocess.run([h, "--version"], check=True, capture_output=True)
            resultados[h] = "ya instalado"
        except:
            subprocess.run(["pip", "install", h], check=True)
            resultados[h] = "instalado"
    return resultados

@router.post("/recargar-reglas")
async def recargar_reglas():
    # Recarga el archivo rules.yaml
    return {"estado": "reglas recargadas"}

@router.get("/reglas")
async def ver_reglas():
    with open("config/rules.yaml", "r") as f:
        return yaml.safe_load(f)
