# ============================================================
# MOTOR DE DETECCIÓN — Patrones de ataque
# ============================================================
import re
import sqlite3
from fastapi import APIRouter, Request
from datetime import datetime

router = APIRouter()
PATRONES = {
    "sql_injection": re.compile(r"(\b(select|union|insert|drop|delete|update)\b.*\b(from|into)\b)|(--)|(;.*--)", re.IGNORECASE),
    "xss": re.compile(r"(<script|javascript:|onerror=|onload=|alert\()", re.IGNORECASE),
    "path_traversal": re.compile(r"(\.\./|\.\.\\)", re.IGNORECASE),
    "command_injection": re.compile(r"(\|.*\||;.*;|&\s*&)", re.IGNORECASE)
}

@router.post("/analizar")
async def analizar(request: Request):
    body = await request.body()
    texto = body.decode() + str(request.query_params)
    amenazas = []
    for nombre, patron in PATRONES.items():
        if patron.search(texto):
            amenazas.append(nombre)
    if amenazas:
        conn = sqlite3.connect("otero_engine.db")
        c = conn.cursor()
        now = datetime.now().isoformat()
        c.execute("INSERT INTO alertas (timestamp, severidad, descripcion, estado) VALUES (?, ?, ?, ?)",
                  (now, "ALTA", f"Detección de {', '.join(amenazas)}", "pendiente"))
        conn.commit()
        conn.close()
        return {"amenaza_detectada": True, "tipos": amenazas}
    return {"amenaza_detectada": False}
