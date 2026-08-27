# ============================================================
# OTERO ENGINE — Motor principal del ecosistema soberano
# ============================================================
import os
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from dotenv import load_dotenv

# Importar todos los motores (en español)
from engines.ai import router as ai_router
from engines.payments import router as payments_router
from engines.files import router as files_router
from engines.web import router as web_router
from engines.storage import router as storage_router
from engines.charges import router as charges_router
from engines.webhooks import router as webhooks_router
from engines.payouts import router as payouts_router
from engines.kyc import router as kyc_router
from engines.balance import router as balance_router
from engines.transactions import router as transactions_router
from engines.scanner import router as scanner_router
from engines.monitor import router as monitor_router
from engines.detector import router as detector_router
from engines.responder import router as responder_router
from engines.reporter import router as reporter_router
from engines.orchestrator import router as orchestrator_router

# Motor de bloqueo de idioma (integrado)
from engines.language_lock import LanguageLockEngine

load_dotenv()

app = FastAPI(title="Otero Engine", version="1.0")
templates = Jinja2Templates(directory="templates")
lang_engine = LanguageLockEngine()

# Middleware para bloqueo de idioma
@app.middleware("http")
async def lock_language_middleware(request: Request, call_next):
    # Se aplica solo a peticiones POST con cuerpo
    if request.method == "POST":
        body = await request.body()
        if body:
            text = body.decode()
            result = lang_engine.process_input(text)
            request.state.response_language = result["response_language"]
    else:
        request.state.response_language = "es"
    response = await call_next(request)
    return response

# Registrar todos los routers
app.include_router(ai_router, prefix="/ai", tags=["IA"])
app.include_router(payments_router, prefix="/pay", tags=["Pagos"])
app.include_router(files_router, prefix="/files", tags=["Archivos"])
app.include_router(web_router, prefix="/web", tags=["Web"])
app.include_router(storage_router, prefix="/data", tags=["Almacenamiento"])
app.include_router(charges_router, prefix="/charges", tags=["Cargos"])
app.include_router(webhooks_router, prefix="/webhook", tags=["Webhooks"])
app.include_router(payouts_router, prefix="/payouts", tags=["Retiros"])
app.include_router(kyc_router, prefix="/kyc", tags=["KYC"])
app.include_router(balance_router, prefix="/balance", tags=["Saldo"])
app.include_router(transactions_router, prefix="/transactions", tags=["Transacciones"])
app.include_router(scanner_router, prefix="/scan", tags=["Escáner"])
app.include_router(monitor_router, prefix="/monitor", tags=["Monitor"])
app.include_router(detector_router, prefix="/detect", tags=["Detector"])
app.include_router(responder_router, prefix="/respond", tags=["Respuesta"])
app.include_router(reporter_router, prefix="/report", tags=["Reportes"])
app.include_router(orchestrator_router, prefix="/orchestrate", tags=["Orquestación"])

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/health")
async def health():
    return {"status": "Otero Engine funcionando", "capas": "❤️💗🐦‍🔥🧬🦷💓🌈🌙"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
