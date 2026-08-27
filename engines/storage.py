# ============================================================
# MOTOR DE ALMACENAMIENTO — SQLite
# ============================================================
import sqlite3
import json
from fastapi import APIRouter

router = APIRouter()
DB_PATH = "otero_engine.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS datos (clave TEXT PRIMARY KEY, valor TEXT)")
    conn.commit()
    conn.close()

init_db()

def guardar_dato(clave, valor):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO datos (clave, valor) VALUES (?, ?)", (clave, json.dumps(valor)))
    conn.commit()
    conn.close()

def obtener_dato(clave):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT valor FROM datos WHERE clave = ?", (clave,))
    row = c.fetchone()
    conn.close()
    if row:
        return json.loads(row[0])
    return None

@router.post("/guardar")
async def guardar(clave: str, valor: dict):
    guardar_dato(clave, valor)
    return {"estado": "guardado", "clave": clave}

@router.get("/obtener/{clave}")
async def obtener(clave: str):
    dato = obtener_dato(clave)
    if dato:
        return dato
    return {"error": "no encontrado"}
