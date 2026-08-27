# ============================================================
# LOGGER CENTRALIZADO — Envía logs a /monitor/log
# ============================================================
import requests
import os

LOG_ENDPOINT = os.getenv("LOG_ENDPOINT", "http://localhost:8000/monitor/log")

def enviar_log(nivel, fuente, mensaje):
    try:
        requests.post(LOG_ENDPOINT, json={"nivel": nivel, "fuente": fuente, "mensaje": mensaje}, timeout=2)
    except:
        print(f"Error al enviar log: {mensaje}")
