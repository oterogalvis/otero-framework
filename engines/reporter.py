# ============================================================
# MOTOR DE REPORTES — Informes diarios/semanales
# ============================================================
import sqlite3
from fastapi import APIRouter
from datetime import datetime, timedelta

router = APIRouter()

@router.get("/diario")
async def reporte_diario():
    conn = sqlite3.connect("otero_engine.db")
    c = conn.cursor()
    ayer = (datetime.now() - timedelta(days=1)).date().isoformat()
    c.execute("SELECT nivel, COUNT(*) FROM logs WHERE timestamp >= ? GROUP BY nivel", (ayer,))
    logs_por_nivel = c.fetchall()
    c.execute("SELECT COUNT(*) FROM alertas WHERE timestamp >= ? AND estado = 'pendiente'", (ayer,))
    pendientes = c.fetchone()[0]
    conn.close()
    return {
        "fecha": datetime.now().date().isoformat(),
        "logs_por_nivel": [{"nivel": r[0], "count": r[1]} for r in logs_por_nivel],
        "alertas_pendientes": pendientes,
        "resumen": f"Se generaron {sum(r[1] for r in logs_por_nivel)} logs. Alertas pendientes: {pendientes}."
    }
