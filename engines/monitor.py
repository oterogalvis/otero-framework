# ============================================================
# MOTOR DE MONITOR — Logs y alertas
# ============================================================
import sqlite3
from datetime import datetime
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()
DB_PATH = "otero_engine.db"

def init_monitor():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS logs (id INTEGER PRIMARY KEY, timestamp TEXT, nivel TEXT, fuente TEXT, mensaje TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS alertas (id INTEGER PRIMARY KEY, timestamp TEXT, severidad TEXT, descripcion TEXT, estado TEXT)")
    conn.commit()
    conn.close()
init_monitor()

class LogEntry(BaseModel):
    nivel: str  # INFO, WARNING, ERROR, CRITICAL
    fuente: str
    mensaje: str

@router.post("/log")
async def ingestar_log(log: LogEntry):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    now = datetime.now().isoformat()
    c.execute("INSERT INTO logs (timestamp, nivel, fuente, mensaje) VALUES (?, ?, ?, ?)",
              (now, log.nivel, log.fuente, log.mensaje))
    if log.nivel in ["ERROR", "CRITICAL"] or "ataque" in log.mensaje.lower():
        c.execute("INSERT INTO alertas (timestamp, severidad, descripcion, estado) VALUES (?, ?, ?, ?)",
                  (now, log.nivel, f"Nivel {log.nivel}: {log.mensaje[:100]}", "pendiente"))
    conn.commit()
    conn.close()
    return {"estado": "registrado"}

@router.get("/alertas")
async def ver_alertas(estado: str = None):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    if estado:
        c.execute("SELECT * FROM alertas WHERE estado = ? ORDER BY timestamp DESC", (estado,))
    else:
        c.execute("SELECT * FROM alertas ORDER BY timestamp DESC")
    rows = c.fetchall()
    conn.close()
    return [{"id": r[0], "timestamp": r[1], "severidad": r[2], "descripcion": r[3], "estado": r[4]} for r in rows]
