from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(
    title="API Segura - Semana 1",
    description="API com cabeçalhos de segurança HTTP (CORS, CSP, HSTS)",
    version="0.2.0",
)

# 1. CORS: apenas o frontend autorizado pode ler respostas desta API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type"],
)

# 2. Middleware para injetar CSP, HSTS e X-Content-Type-Options em todas as respostas
@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["Content-Security-Policy"] = (
        "default-src 'self'; script-src 'self'; object-src 'none'; frame-ancestors 'none';"
    )
    response.headers["Strict-Transport-Security"] = (
        "max-age=31536000; includeSubDomains; preload"
    )
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response

class MensagemInput(BaseModel):
    autor: str
    conteudo: str

@app.get("/health")
def health_check():
    return {"status": "online", "seguranca": "CORS, CSP e HSTS ativos"}

@app.post("/eco", status_code=201)
def ecoar_mensagem(dados: MensagemInput):
    return {
        "recebido_de": dados.autor,
        "eco": dados.conteudo,
        "tamanho_caracteres": len(dados.conteudo),
    }