# Publicação do EcoPoint

## Frontend (Vercel)
- Importe este repositório no Vercel.
- Root Directory: `./` (raiz do repositório).
- Framework: Vite. Build Command: `npm run build`. Output Directory: `dist`.
- Environment Variable: `VITE_API_URL` = URL pública do serviço FastAPI no Render (sem `/` no final).
- O arquivo `vercel.json` já configura o fallback do Vue Router.

## Backend (Render)
- Crie um Web Service usando o mesmo repositório.
- O arquivo `render.yaml` descreve rootDir, comandos, disco e variáveis. Também é possível preencher manualmente: Root Directory `back-end`; Build Command `pip install -r requirements.txt`; Start Command `python seed.py && uvicorn main:app --host 0.0.0.0 --port $PORT`.
- Configure `CORS_ORIGINS` com a URL do frontend Vercel (ex.: `https://seu-projeto.vercel.app`) e, se necessário, também a URL de preview.
- O SQLite foi configurado para usar `DATABASE_URL`. O disco persistente do Render fica em `/var/data`. O disco persistente exige serviço pago no Render; sem ele, o SQLite pode ser apagado em reinicializações/redeploys.
- `CHAVE_SECRETA` deve ser uma chave longa e aleatória; o Blueprint gera uma automaticamente.

## Ordem de publicação
1. Publique primeiro a API no Render.
2. Copie a URL `https://...onrender.com`.
3. Publique o frontend na Vercel com `VITE_API_URL` apontando para essa URL.
4. Copie o domínio Vercel e coloque-o em `CORS_ORIGINS` no Render.
5. Faça redeploy dos dois serviços e teste `/docs`, cadastro e login.

## Desenvolvimento local
Sem `DATABASE_URL`, o backend continua usando `./ecopoint.db`. Sem `VITE_API_URL`, o frontend continua apontando para `http://127.0.0.1:8000`.

## Área da cooperativa recuperada

A área da cooperativa foi reintegrada ao frontend:
- Acesso: `/cooperativa`
- Painel: `/cooperativa/dashboard`
- Credenciais demonstrativas: `cooperativa@ecopoint.com` / `123456`

A implementação recuperada ainda usa `localStorage` para entregas e materiais.
Ela não está integrada às rotas da API/backend. Para persistência compartilhada
entre dispositivos, será necessário conectar essas telas aos endpoints do backend.
