from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(
    title="API Base - Semana 1",
    description="API inicial para estudos de HTTP, Segurança e Interceptação",
    version="0.1.0",
)

# Define o formato esperado dos dados enviados no POST
class MensagemInput(BaseModel):
    autor: str
    conteudo: str

@app.get("/health")
def health_check():
    return {"status": "online", "mensagem": "API rodando normalmente"}

@app.post("/eco", status_code=201)
def ecoar_mensagem(dados: MensagemInput):
    return {
        "recebido_de": dados.autor,
        "eco": dados.conteudo,
        "tamanho_caracteres": len(dados.conteudo),
    }