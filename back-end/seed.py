from database import SessionLocal, engine, Base
from datetime import datetime

from models import Material, Recompensa, EcoHub, Usuario, Movimentacao
from seguranca import gerar_hash

Base.metadata.create_all(bind=engine)

db = SessionLocal()


if db.query(Material).count() == 0:
    db.add_all([
        Material(nome="Papel", pontos=20),
        Material(nome="Vidro", pontos=30),
        Material(nome="Plástico", pontos=50),
        Material(nome="Metais", pontos=80),
        Material(nome="Alumínio", pontos=120),
    ])
    db.commit()
    print("Materiais cadastrados!")
else:
    print("Materiais já existem, nada a fazer.")


if db.query(Recompensa).count() == 0:
    db.add_all([
        Recompensa(valor=5, pontos=500, parceiro="Supermercado parceiro"),
        Recompensa(valor=10, pontos=1000, parceiro="Supermercado parceiro"),
        Recompensa(valor=15, pontos=1500, parceiro="Supermercado parceiro"),
        Recompensa(valor=25, pontos=2500, parceiro="Supermercado parceiro"),
    ])
    db.commit()
    print("Recompensas cadastradas!")
else:
    print("Recompensas já existem, nada a fazer.")


TODOS_MATERIAIS = ["Papel", "Vidro", "Plástico", "Metais", "Alumínio"]

if db.query(EcoHub).count() == 0:
    db.add_all([
        EcoHub(
            nome="EcoHub Macedo",
            endereco="Rua Soldado Estanislau Wojcik, 26",
            bairro="Vila Sant Anna",
            cidade="Guarulhos",
            estado="SP",
            cep="07112-210",
            horario="Consultar unidade",
            materiais=TODOS_MATERIAIS,
            latitude=-23.464,
            longitude=-46.518,
            localizacao_aproximada=True,
        ),
        EcoHub(
            nome="EcoHub Bom Clima",
            endereco="Av. João Bernardo de Medeiros, 800",
            bairro="Jardim Bom Clima",
            cidade="Guarulhos",
            estado="SP",
            cep="",
            horario="Consultar unidade",
            materiais=TODOS_MATERIAIS,
            latitude=-23.451,
            longitude=-46.518,
            localizacao_aproximada=True,
        ),
        EcoHub(
            nome="EcoHub Gopoúva",
            endereco="Rua Guarulhos, 34",
            bairro="Gopoúva",
            cidade="Guarulhos",
            estado="SP",
            cep="07022-020",
            horario="Consultar unidade",
            materiais=TODOS_MATERIAIS,
            latitude=-23.466,
            longitude=-46.545,
            localizacao_aproximada=True,
        ),
        EcoHub(
            nome="EcoHub Vila Galvão",
            endereco="Av. Faustino Ramalho, 977",
            bairro="Vila Galvão",
            cidade="Guarulhos",
            estado="SP",
            cep="",
            horario="Consultar unidade",
            materiais=TODOS_MATERIAIS,
            latitude=-23.452,
            longitude=-46.562,
            localizacao_aproximada=True,
        ),
        EcoHub(
            nome="EcoHub Pimentas",
            endereco="Rua Itália, 13",
            bairro="Parque das Nações",
            cidade="Guarulhos",
            estado="SP",
            cep="07243-313",
            horario="Consultar unidade",
            materiais=TODOS_MATERIAIS,
            latitude=-23.457,
            longitude=-46.418,
            localizacao_aproximada=True,
        ),
        EcoHub(
            nome="EcoHub Cumbica",
            endereco="Av. Berinepe, 99",
            bairro="Jardim Cumbica",
            cidade="Guarulhos",
            estado="SP",
            cep="",
            horario="Consultar unidade",
            materiais=TODOS_MATERIAIS,
            latitude=-23.459,
            longitude=-46.460,
            localizacao_aproximada=True,
        ),
    ])
    db.commit()
    print("EcoHubs cadastrados!")
else:
    print("EcoHubs já existem, nada a fazer.")


if not db.query(Usuario).filter(Usuario.email == "demo@ecopoint.com").first():
    db.add(Usuario(nome="Reciclador", email="demo@ecopoint.com", senha_hash=gerar_hash("eco123")))
    db.commit()
    print("Usuário demo cadastrado!")
else:
    print("Usuário demo já existe, nada a fazer.")


demo = db.query(Usuario).filter(Usuario.email == "demo@ecopoint.com").first()

if db.query(Movimentacao).filter(Movimentacao.usuario_id == demo.id).count() == 0:
    db.add_all([
        Movimentacao(usuario_id=demo.id, tipo="entrada", titulo="Entrega de vidro",
                     descricao="10 kg de vidro", pontos=300, material="Vidro", peso=10,
                     data=datetime(2026, 11, 12)),
        Movimentacao(usuario_id=demo.id, tipo="entrada", titulo="Entrega de plástico",
                     descricao="9 kg de plástico", pontos=450, material="Plástico", peso=9,
                     data=datetime(2026, 11, 10)),
        Movimentacao(usuario_id=demo.id, tipo="entrada", titulo="Entrega de papel",
                     descricao="20 kg de papel", pontos=400, material="Papel", peso=20,
                     data=datetime(2026, 11, 14)),
        Movimentacao(usuario_id=demo.id, tipo="resgate", titulo="Resgate de vale-desconto",
                     descricao="Vale de R$ 5,00", pontos=-500,
                     data=datetime(2026, 11, 16)),
        Movimentacao(usuario_id=demo.id, tipo="entrada", titulo="Entrega de plástico",
                     descricao="10 kg de plástico", pontos=500, material="Plástico", peso=10,
                     data=datetime(2026, 11, 18)),
        Movimentacao(usuario_id=demo.id, tipo="entrada", titulo="Entrega de alumínio",
                     descricao="5 kg de alumínio", pontos=600, material="Alumínio", peso=5,
                     data=datetime(2026, 11, 20)),
    ])
    db.commit()
    print("Histórico da conta demo cadastrado!")
else:
    print("Histórico da conta demo já existe, nada a fazer.")


cooperativa_demo = db.query(Usuario).filter(Usuario.email == "cooperativa@ecopoint.com").first()
if not cooperativa_demo:
    db.add(Usuario(
        nome="Cooperativa EcoPoint",
        email="cooperativa@ecopoint.com",
        senha_hash=gerar_hash("123456"),
        tipo="cooperativa",
    ))
    db.commit()
    print("Acesso demonstrativo da cooperativa cadastrado!")
else:
    if cooperativa_demo.tipo != "cooperativa":
        cooperativa_demo.tipo = "cooperativa"
        db.commit()
    print("Acesso demonstrativo da cooperativa já existe.")

db.close()
