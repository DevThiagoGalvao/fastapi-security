# API Segura com FastAPI — Fundamentos HTTP, CORS, CSP e HSTS

Projeto desenvolvido para aplicar na prática fundamentos de comunicação HTTP, construção de APIs REST em Python e validação de cabeçalhos de segurança via interceptação de tráfego.

## Stack Utilizada
- **Linguagem & Framework:** Python 3, FastAPI, Uvicorn, Pydantic
- **Ambiente & Versionamento:** Linux (WSL Ubuntu), Git, GitHub (autenticação SSH)
- **Análise de Segurança:** Burp Suite Community Edition (Proxy & Repeater)

## Proteções Implementadas
- **CORS (`CORSMiddleware`):** Restringe o compartilhamento de recursos entre origens apenas ao domínio confiável (`http://localhost:3000`), bloqueando leituras não autorizadas via navegador.
- **CSP (`Content-Security-Policy`):** Define `default-src 'self'` e `script-src 'self'`, mitigando ataques de Cross-Site Scripting (XSS).
- **HSTS (`Strict-Transport-Security`):** Força conexões seguras via HTTPS (`max-age=31536000`), prevenindo ataques de *SSL Stripping*.
- **Anti-MIME Sniffing (`X-Content-Type-Options: nosniff`):** Impede que o navegador interprete arquivos fora do `Content-Type` declarado.

## Como Executar Localmente
```bash
git clone git@github.com:SEU-USUARIO/semana1-fastapi-security.git
cd semana1-fastapi-security
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload
