
import os

from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from app.cloud import cloud_info, check_gpu
from app.agent import get_agent_info

app = FastAPI(
    title="NYKZ CLOUD",
    version="0.6.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "X-NYKZ-TOKEN"]
)

TOKEN = os.getenv("NYKZ_TOKEN")
pc_status = "desligado"
remote_agent = {}


def authorize(token):
    if not TOKEN:
        raise HTTPException(
            status_code=503,
            detail="Token não configurado"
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
        "version": "0.6.0"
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
    return {"success": True, "pc": pc_status}


@app.post("/pc/stop")
def stop(x_nykz_token: str = Header(default="")):
    global pc_status
    authorize(x_nykz_token)
    pc_status = "desligado"
    return {"success": True, "pc": pc_status}


@app.get("/cloud/info")
def get_cloud_info():
    return cloud_info()


@app.get("/cloud/gpu")
def get_cloud_gpu():
    return {"gpu": check_gpu()}


@app.get("/agent/info")
def get_agent():
    return get_agent_info()


@app.post("/agent/register")
def register_agent(
    data: dict,
    x_nykz_token: str = Header(default="")
):
    global remote_agent
    authorize(x_nykz_token)

    remote_agent = data

    return {
        "success": True,
        "message": "PC remoto conectado"
    }


@app.get("/agent/status")
def agent_status():
    return {
        "connected": bool(remote_agent),
        "machine": remote_agent
    }
