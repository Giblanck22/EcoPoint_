import os
from datetime import datetime, timedelta, timezone
import bcrypt
import jwt
from dotenv import load_dotenv

load_dotenv()
CHAVE_SECRETA = os.getenv('CHAVE_SECRETA', '')
if len(CHAVE_SECRETA.encode()) < 32 or CHAVE_SECRETA in {'troque-esta-chave-no-arquivo-env', 'gere-uma-chave-segura-para-seu-ambiente'}:
    raise RuntimeError('Configure CHAVE_SECRETA com uma chave aleatória de pelo menos 32 bytes no .env.')
ALGORITMO = 'HS256'
HORAS_VALIDADE = 8

def gerar_hash(senha: str) -> str:
    return bcrypt.hashpw(senha.encode(), bcrypt.gensalt()).decode()

def verificar_senha(senha: str, senha_hash: str) -> bool:
    try:
        return bcrypt.checkpw(senha.encode(), senha_hash.encode())
    except (ValueError, TypeError):
        return False

def criar_token(usuario_id: int) -> str:
    agora = datetime.now(timezone.utc)
    return jwt.encode({'sub': str(usuario_id), 'iat': agora, 'exp': agora + timedelta(hours=HORAS_VALIDADE)}, CHAVE_SECRETA, algorithm=ALGORITMO)

def ler_token(token: str) -> int | None:
    try:
        dados = jwt.decode(token, CHAVE_SECRETA, algorithms=[ALGORITMO], options={'require': ['sub', 'exp', 'iat']})
        usuario_id = int(dados['sub'])
        return usuario_id if usuario_id > 0 else None
    except (jwt.PyJWTError, ValueError, TypeError, KeyError):
        return None
