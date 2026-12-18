import os
from fastapi import FastAPI, Header, HTTPException

app = FastAPI(
    title="NYKZ CLOUD",
    version="0.2.0"
)

TOKEN = os.getenv("NYKZ_TOKEN")
pc_status = "desligado"


def authorize(token):
    if not TOKEN:
        raise HTTPException(
            status_code=503,
            detail="Token do servidor não configurado"
        )

    if token != TOKEN:
        raise HTTPException(
            status_code=401,
            detail="Token inválido"
        )


@app.get("/")
def home():
    return {
        "name": "NYKZ CLOUD",
        "status": "online",
        "version": "0.2.0"
    }


@app.get("/health")
def health():
    return {"api": "online"}


@app.get("/pc/status")
def status():
    return {"pc": pc_status}


@app.post("/pc/start")
def start(x_nykz_token: str = Header(default="")):
    global pc_status
    authorize(x_nykz_token)
    pc_status = "solicitado"
    return {
        "success": True,
        "message": "Solicitação de inicialização recebida",
        "pc": pc_status
    }


@app.post("/pc/stop")
def stop(x_nykz_token: str = Header(default="")):
    global pc_status
    authorize(x_nykz_token)
    pc_status = "desligado"
    return {
        "success": True,
        "message": "Solicitação de desligamento recebida",
        "pc": pc_status
    }
