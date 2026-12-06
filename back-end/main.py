import math
import os
import re
from datetime import datetime

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
from sqlalchemy import func, text
from sqlalchemy.exc import OperationalError
from sqlalchemy.orm import Session
from database import engine, Base, get_db
from seguranca import gerar_hash, verificar_senha, criar_token, ler_token
import models

app = FastAPI()


def bloquear_escrita(db: Session):
    # SQLite: serializa as operações de escrita antes das leituras críticas.
    # A sessão de autenticação pode já ter iniciado uma transação lógica.
    try:
        db.rollback()
        db.execute(text("BEGIN IMMEDIATE"))
    except OperationalError as exc:
        db.rollback()
        raise HTTPException(status_code=503, detail="Banco ocupado. Tente novamente.") from exc


def usuario_comum(usuario: models.Usuario):
    if usuario.tipo != "usuario":
        raise HTTPException(status_code=403, detail="Acesso exclusivo do usuário.")


origens_permitidas = [
    origem.strip()
    for origem in os.getenv("CORS_ORIGINS", "http://localhost:5173,http://127.0.0.1:5173").split(",")
    if origem.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origens_permitidas,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)


@app.get("/materiais")
def listar_materiais(db: Session = Depends(get_db)):
    return db.query(models.Material).all()


@app.get("/recompensas")
def listar_recompensas(db: Session = Depends(get_db)):
    return db.query(models.Recompensa).all()


@app.get("/ecohubs")
def listar_ecohubs(db: Session = Depends(get_db)):
    return db.query(models.EcoHub).all()


class CadastroEntrada(BaseModel):
    nome: str
    email: str
    senha: str


@app.post("/auth/cadastro", status_code=201)
def cadastrar(dados: CadastroEntrada, db: Session = Depends(get_db)):
    bloquear_escrita(db)
    nome = dados.nome.strip()
    email = dados.email.strip().lower()

    if len(nome) < 3:
        raise HTTPException(status_code=400, detail="Informe seu nome completo.")

    if not re.match(r"^[^\s@]+@[^\s@]+\.[^\s@]+$", email):
        raise HTTPException(status_code=400, detail="Informe um e-mail válido.")

    if len(dados.senha.encode("utf-8")) > 72:
        raise HTTPException(status_code=400, detail="A senha deve ter no máximo 72 bytes.")
    if len(dados.senha) < 6:
        raise HTTPException(status_code=400, detail="A senha deve possuir pelo menos 6 caracteres.")

    existe = db.query(models.Usuario).filter(models.Usuario.email == email).first()
    if existe:
        raise HTTPException(status_code=409, detail="Este e-mail já está cadastrado.")

    usuario = models.Usuario(nome=nome, email=email, senha_hash=gerar_hash(dados.senha))
    db.add(usuario)
    db.commit()
    db.refresh(usuario)

    return {"id": usuario.id, "nome": usuario.nome, "email": usuario.email, "tipo": usuario.tipo}


class LoginEntrada(BaseModel):
    email: str
    senha: str


@app.post("/auth/login")
def login(dados: LoginEntrada, db: Session = Depends(get_db)):
    email = dados.email.strip().lower()

    usuario = db.query(models.Usuario).filter(models.Usuario.email == email).first()

    if not usuario or not verificar_senha(dados.senha, usuario.senha_hash):
        raise HTTPException(status_code=401, detail="E-mail ou senha incorretos.")

    return {
        "token": criar_token(usuario.id),
        "usuario": {"id": usuario.id, "nome": usuario.nome, "email": usuario.email, "tipo": usuario.tipo},
    }


bearer = HTTPBearer(auto_error=False)


def usuario_logado(
    credenciais: HTTPAuthorizationCredentials | None = Depends(bearer),
    db: Session = Depends(get_db),
):
    if credenciais is None:
        raise HTTPException(status_code=401, detail="Faça login novamente.")
    usuario_id = ler_token(credenciais.credentials)
    usuario = db.get(models.Usuario, usuario_id) if usuario_id else None

    if not usuario:
        raise HTTPException(status_code=401, detail="Sessão inválida ou expirada. Faça login novamente.")

    return usuario


@app.get("/auth/me")
def quem_sou_eu(usuario: models.Usuario = Depends(usuario_logado)):
    return {"id": usuario.id, "nome": usuario.nome, "email": usuario.email, "tipo": usuario.tipo}




def formatar_movimentacao(mov: models.Movimentacao):
    return {
        "id": mov.id,
        "tipo": mov.tipo,
        "titulo": mov.titulo,
        "descricao": mov.descricao,
        "data": mov.data.strftime("%d/%m/%Y"),
        "pontos": mov.pontos,
        "material": mov.material,
        "peso": mov.peso,
    }


def calcular_saldo(db: Session, usuario_id: int) -> int:
    total = (
        db.query(func.sum(models.Movimentacao.pontos))
        .filter(models.Movimentacao.usuario_id == usuario_id)
        .scalar()
    )
    return total or 0


@app.get("/movimentacoes")
def listar_movimentacoes(
    usuario: models.Usuario = Depends(usuario_logado),
    db: Session = Depends(get_db),
):
    movimentacoes = (
        db.query(models.Movimentacao)
        .filter(models.Movimentacao.usuario_id == usuario.id)
        .order_by(models.Movimentacao.data.desc(), models.Movimentacao.id.desc())
        .all()
    )
    return [formatar_movimentacao(mov) for mov in movimentacoes]


@app.get("/saldo")
def ver_saldo(
    usuario: models.Usuario = Depends(usuario_logado),
    db: Session = Depends(get_db),
):
    return {"saldo": calcular_saldo(db, usuario.id)}


class EntregaEntrada(BaseModel):
    material_id: int
    peso: float


@app.post("/entregas", status_code=201)
def registrar_entrega(
    dados: EntregaEntrada,
    usuario: models.Usuario = Depends(usuario_logado),
    db: Session = Depends(get_db),
):
    raise HTTPException(status_code=403, detail="Entregas devem ser registradas e confirmadas pela cooperativa.")


class ResgateEntrada(BaseModel):
    recompensa_id: int


@app.post("/resgates", status_code=201)
def resgatar_recompensa(
    dados: ResgateEntrada,
    usuario: models.Usuario = Depends(usuario_logado),
    db: Session = Depends(get_db),
):
    bloquear_escrita(db)
    usuario_comum(usuario)
    recompensa = db.get(models.Recompensa, dados.recompensa_id)
    if not recompensa:
        raise HTTPException(status_code=404, detail="Recompensa não encontrada.")

    # Regra: não pode gastar mais pontos do que tem
    if recompensa.pontos <= 0:
        raise HTTPException(status_code=400, detail="Recompensa inválida.")
    if calcular_saldo(db, usuario.id) < recompensa.pontos:
        raise HTTPException(status_code=400, detail="Saldo insuficiente.")

    mov = models.Movimentacao(
        usuario_id=usuario.id,
        tipo="resgate",
        titulo="Resgate de vale-desconto",
        descricao=f"Vale de R$ {recompensa.valor},00",
        pontos=-recompensa.pontos,
    )
    db.add(mov)
    db.commit()
    db.refresh(mov)

    return {"movimentacao": formatar_movimentacao(mov), "saldo": calcular_saldo(db, usuario.id)}


# ---------------- COOPERATIVA ----------------

def cooperativa_logada(usuario: models.Usuario = Depends(usuario_logado)):
    if usuario.tipo != "cooperativa":
        raise HTTPException(status_code=403, detail="Acesso exclusivo da cooperativa.")
    return usuario


def formatar_entrega_cooperativa(entrega: models.EntregaCooperativa, db: Session):
    usuario = db.get(models.Usuario, entrega.usuario_id)
    material = db.get(models.Material, entrega.material_id)
    return {
        "id": entrega.id,
        "cooperado": usuario.nome if usuario else "Usuário não encontrado",
        "cooperado_email": usuario.email if usuario else "",
        "material": material.nome if material else "Material removido",
        "material_id": entrega.material_id,
        "peso": entrega.peso_informado,
        "peso_confirmado": entrega.peso_confirmado,
        "data": entrega.data_entrega.strftime("%Y-%m-%d"),
        "observacoes": entrega.observacoes or "",
        "status": entrega.status,
        "criada_em": entrega.criada_em.isoformat() if entrega.criada_em else None,
    }


class EntregaCooperativaEntrada(BaseModel):
    cooperado_email: str
    material_id: int
    peso: float = Field(gt=0, allow_inf_nan=False, le=1000000)
    data: str
    observacoes: str = ""


class ConfirmarPesoEntrada(BaseModel):
    peso_confirmado: float = Field(gt=0, allow_inf_nan=False, le=1000000)


class MaterialCooperativaEntrada(BaseModel):
    nome: str = Field(min_length=2, max_length=80)
    pontos: int | None = Field(default=None, ge=0, le=1000000)


@app.get("/cooperativa/entregas")
def listar_entregas_cooperativa(
    cooperativa: models.Usuario = Depends(cooperativa_logada),
    db: Session = Depends(get_db),
):
    entregas = (
        db.query(models.EntregaCooperativa)
        .filter(models.EntregaCooperativa.cooperativa_id == cooperativa.id)
        .order_by(models.EntregaCooperativa.id.desc())
        .all()
    )
    return [formatar_entrega_cooperativa(item, db) for item in entregas]


@app.post("/cooperativa/entregas", status_code=201)
def cadastrar_entrega_cooperativa(
    dados: EntregaCooperativaEntrada,
    cooperativa: models.Usuario = Depends(cooperativa_logada),
    db: Session = Depends(get_db),
):
    bloquear_escrita(db)
    email = dados.cooperado_email.strip().lower()
    usuario = db.query(models.Usuario).filter(models.Usuario.email == email).first()
    if not usuario or usuario.tipo != "usuario":
        raise HTTPException(status_code=404, detail="Não encontramos um cooperado com esse e-mail.")
    material = db.get(models.Material, dados.material_id)
    if not material:
        raise HTTPException(status_code=404, detail="Material não encontrado.")
    try:
        data_entrega = datetime.strptime(dados.data, "%Y-%m-%d")
    except ValueError:
        raise HTTPException(status_code=400, detail="Data da entrega inválida.")

    entrega = models.EntregaCooperativa(
        usuario_id=usuario.id, cooperativa_id=cooperativa.id,
        material_id=material.id, peso_informado=dados.peso,
        peso_confirmado=None, data_entrega=data_entrega,
        observacoes=dados.observacoes.strip(), status="Pendente",
    )
    db.add(entrega)
    db.commit()
    db.refresh(entrega)
    return formatar_entrega_cooperativa(entrega, db)


@app.patch("/cooperativa/entregas/{entrega_id}/confirmar")
def confirmar_entrega_cooperativa(
    entrega_id: int, dados: ConfirmarPesoEntrada,
    cooperativa: models.Usuario = Depends(cooperativa_logada),
    db: Session = Depends(get_db),
):
    bloquear_escrita(db)
    entrega = (
        db.query(models.EntregaCooperativa)
        .filter(models.EntregaCooperativa.id == entrega_id,
                models.EntregaCooperativa.cooperativa_id == cooperativa.id)
        .first()
    )
    if not entrega:
        raise HTTPException(status_code=404, detail="Entrega não encontrada.")
    if entrega.status != "Pendente":
        raise HTTPException(status_code=409, detail="Esta entrega já foi confirmada.")

    material = db.get(models.Material, entrega.material_id)
    usuario = db.get(models.Usuario, entrega.usuario_id)
    if not material or not usuario:
        raise HTTPException(status_code=400, detail="Não foi possível localizar o material ou cooperado.")

    pontos = math.floor(dados.peso_confirmado * material.pontos)
    peso_texto = f"{dados.peso_confirmado:g}".replace(".", ",")
    movimentacao = models.Movimentacao(
        usuario_id=usuario.id, tipo="entrada",
        titulo=f"Entrega de {material.nome.lower()}",
        descricao=f"{peso_texto} kg de {material.nome.lower()}",
        pontos=pontos, material=material.nome, peso=dados.peso_confirmado,
    )
    entrega.peso_confirmado = dados.peso_confirmado
    entrega.status = "Confirmada"
    entrega.confirmada_em = datetime.now()
    db.add(movimentacao)
    db.commit()
    db.refresh(entrega)
    return {
        "entrega": formatar_entrega_cooperativa(entrega, db),
        "pontos_creditados": pontos,
        "saldo": calcular_saldo(db, usuario.id),
    }


@app.post("/cooperativa/materiais", status_code=201)
def cadastrar_material_cooperativa(
    dados: MaterialCooperativaEntrada,
    cooperativa: models.Usuario = Depends(cooperativa_logada),
    db: Session = Depends(get_db),
):
    bloquear_escrita(db)
    nome = dados.nome.strip()
    if len(nome) < 2:
        raise HTTPException(status_code=400, detail="Informe um nome válido.")
    existente = db.query(models.Material).filter(func.lower(models.Material.nome) == nome.lower()).first()
    if existente:
        raise HTTPException(status_code=409, detail="Esse material já está cadastrado.")
    material = models.Material(nome=nome, pontos=dados.pontos if dados.pontos is not None else 20)
    db.add(material)
    db.commit()
    db.refresh(material)
    return {"id": material.id, "nome": material.nome, "pontos": material.pontos}


@app.patch("/cooperativa/materiais/{material_id}")
def editar_material_cooperativa(
    material_id: int, dados: MaterialCooperativaEntrada,
    cooperativa: models.Usuario = Depends(cooperativa_logada),
    db: Session = Depends(get_db),
):
    bloquear_escrita(db)
    material = db.get(models.Material, material_id)
    if not material:
        raise HTTPException(status_code=404, detail="Material não encontrado.")
    nome = dados.nome.strip()
    if len(nome) < 2:
        raise HTTPException(status_code=400, detail="Informe um nome válido.")
    existente = db.query(models.Material).filter(
        func.lower(models.Material.nome) == nome.lower(), models.Material.id != material_id
    ).first()
    if existente:
        raise HTTPException(status_code=409, detail="Já existe um material com esse nome.")
    material.nome = nome
    if dados.pontos is not None:
        material.pontos = dados.pontos
    db.commit()
    db.refresh(material)
    return {"id": material.id, "nome": material.nome, "pontos": material.pontos}


@app.delete("/cooperativa/materiais/{material_id}", status_code=204)
def excluir_material_cooperativa(
    material_id: int,
    cooperativa: models.Usuario = Depends(cooperativa_logada),
    db: Session = Depends(get_db),
):
    bloquear_escrita(db)
    material = db.get(models.Material, material_id)
    if not material:
        raise HTTPException(status_code=404, detail="Material não encontrado.")
    usado = db.query(models.EntregaCooperativa).filter(
        models.EntregaCooperativa.material_id == material_id
    ).first()
    if usado:
        raise HTTPException(status_code=409, detail="Esse material já possui entregas e não pode ser excluído.")
    db.delete(material)
    db.commit()
    return None
