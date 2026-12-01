from datetime import datetime

from sqlalchemy import JSON, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column
from database import Base


class Material(Base):
    __tablename__ = "materiais"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(unique=True)
    pontos: Mapped[int]


class Recompensa(Base):
    __tablename__ = "recompensas"

    id: Mapped[int] = mapped_column(primary_key=True)
    valor: Mapped[int]
    pontos: Mapped[int]
    parceiro: Mapped[str]


class EcoHub(Base):
    __tablename__ = "ecohubs"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    endereco: Mapped[str]
    bairro: Mapped[str]
    cidade: Mapped[str]
    estado: Mapped[str]
    cep: Mapped[str]
    horario: Mapped[str]
    materiais: Mapped[list] = mapped_column(JSON)
    latitude: Mapped[float]
    longitude: Mapped[float]
    localizacao_aproximada: Mapped[bool]


class Usuario(Base):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
    senha_hash: Mapped[str]
    tipo: Mapped[str] = mapped_column(default="usuario")


class Movimentacao(Base):
    __tablename__ = "movimentacoes"

    id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))
    tipo: Mapped[str]
    titulo: Mapped[str]
    descricao: Mapped[str]
    pontos: Mapped[int]
    material: Mapped[str | None]
    peso: Mapped[float | None]
    data: Mapped[datetime] = mapped_column(default=datetime.now)


class EntregaCooperativa(Base):
    __tablename__ = "entregas_cooperativa"

    id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))
    cooperativa_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))
    material_id: Mapped[int] = mapped_column(ForeignKey("materiais.id"))
    peso_informado: Mapped[float]
    peso_confirmado: Mapped[float | None]
    data_entrega: Mapped[datetime]
    observacoes: Mapped[str | None]
    status: Mapped[str] = mapped_column(default="Pendente")
    criada_em: Mapped[datetime] = mapped_column(default=datetime.now)
    confirmada_em: Mapped[datetime | None]
