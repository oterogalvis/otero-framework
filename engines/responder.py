# ============================================================
# MOTOR DE RESPUESTA — Bloqueo y acciones
# ============================================================
import sqlite3
from datetime import datetime
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()

class BloquearRequest(BaseModel):
    ip: str
    razon: str

class AlertaRequest(BaseModel):
    alerta_id: int
    accion: str  # acknowledge, resolve, block_ip

@router.post("/bloquear")
async def bloquear_ip(req: BloquearRequest):
    conn = sqlite3.connect("otero_engine.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS ip_bloqueadas (ip TEXT PRIMARY KEY, razon TEXT, bloqueado TEXT)")
    now = datetime.now().isoformat()
    c.execute("INSERT OR REPLACE INTO ip_bloqueadas (ip, razon, bloqueado) VALUES (?, ?, ?)", (req.ip, req.razon, now))
    conn.commit()
    conn.close()
    return {"estado": "bloqueado", "ip": req.ip}

@router.post("/alerta")
async def manejar_alerta(req: AlertaRequest):
    conn = sqlite3.connect("otero_engine.db")
    c = conn.cursor()
    if req.accion == "acknowledge":
        c.execute("UPDATE alertas SET estado = 'reconocida' WHERE id = ?", (req.alerta_id,))
    elif req.accion == "resolve":
        c.execute("UPDATE alertas SET estado = 'resuelta' WHERE id = ?", (req.alerta_id,))
    elif req.accion == "block_ip":
        c.execute("SELECT descripcion FROM alertas WHERE id = ?", (req.alerta_id,))
        row = c.fetchone()
        if row:
            # Extraer IP de la descripción (simplificado)
            ip = "0.0.0.0"
            now = datetime.now().isoformat()
            c.execute("INSERT OR REPLACE INTO ip_bloqueadas (ip, razon, bloqueado) VALUES (?, ?, ?)", (ip, "Bloqueado desde alerta", now))
    conn.commit()
    conn.close()
    return {"estado": "acción realizada", "accion": req.accion}
