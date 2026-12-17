TOKEN = os.getenv("NYKZ_TOKEN")

def authorize(token):
    if not TOKEN:
        raise HTTPException(
            status_code=503,
            detail="Token do servidor não configurado"
        )
    if token != TOKEN:
        raise HTTPException(status_code=401, detail="Token inválido")

def authorize(token):
    if not TOKEN:
        raise HTTPException(
            status_code=503,
            detail="Token do servidor não configurado"
        )
    if token != TOKEN:
        raise HTTPException(status_code=401, detail="Token inválido")
