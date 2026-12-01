import os
from datetime import datetime, timedelta, timezone

import bcrypt
import jwt
from dotenv import load_dotenv

load_dotenv()

CHAVE_SECRETA = os.getenv("CHAVE_SECRETA", "troque-esta-chave-no-arquivo-env")
ALGORITMO = "HS256"
HORAS_VALIDADE = 8


def gerar_hash(senha: str) -> str:
    return bcrypt.hashpw(senha.encode(), bcrypt.gensalt()).decode()


def verificar_senha(senha: str, senha_hash: str) -> bool:
    return bcrypt.checkpw(senha.encode(), senha_hash.encode())


def criar_token(usuario_id: int) -> str:
    dados = {
        "sub": str(usuario_id),
        "exp": datetime.now(timezone.utc) + timedelta(hours=HORAS_VALIDADE),
    }
    return jwt.encode(dados, CHAVE_SECRETA, algorithm=ALGORITMO)


def ler_token(token: str) -> int | None:
   
    try:
        dados = jwt.decode(token, CHAVE_SECRETA, algorithms=[ALGORITMO])
        return int(dados["sub"])
    except jwt.PyJWTError:
        return None