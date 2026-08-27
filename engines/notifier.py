# ============================================================
# MOTOR DE NOTIFICACIONES — Telegram y Email
# ============================================================
import os
import requests

TELEGRAM_BOT = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT = os.getenv("TELEGRAM_CHAT_ID")

def enviar_telegram(mensaje):
    if not TELEGRAM_BOT or not TELEGRAM_CHAT:
        print("Telegram no configurado.")
        return
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT}/sendMessage"
    try:
        requests.post(url, json={"chat_id": TELEGRAM_CHAT, "text": f"🔐 Alerta Otero\n\n{mensaje}"}, timeout=2)
    except Exception as e:
        print(f"Error Telegram: {e}")
