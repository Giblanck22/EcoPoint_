# EcoPoint - Back-end (API)

API do EcoPoint feita em **Python + FastAPI**, com banco de dados **SQLite** (SQLAlchemy), senhas protegidas com **bcrypt** e login por **token JWT**.

## Como rodar

Pré-requisito: Python 3.11 ou mais recente instalado.

Todos os comandos abaixo são executados dentro da pasta `back-end`.

**1. Criar e ativar o ambiente virtual**

```
python -m venv .venv
.venv\Scripts\activate
```

(No Linux/Mac: `source .venv/bin/activate`)

**2. Instalar as dependências**

```
pip install -r requirements.txt
```

**3. Criar o arquivo `.env`** (opcional, mas recomendado)

Crie um arquivo chamado `.env` nesta pasta com uma linha:

```
CHAVE_SECRETA=coloque-aqui-um-texto-longo-e-aleatorio
```

Para gerar uma chave: `python -c "import secrets; print(secrets.token_hex(32))"`

**4. Criar o banco e os dados iniciais**

```
python seed.py
```

Isso cria o arquivo `ecopoint.db` com os materiais, recompensas, EcoHubs, conta de usuário demonstrativa e conta da cooperativa.

**5. Ligar a API**

```
python -m uvicorn main:app --reload
```

A API fica em `http://127.0.0.1:8000`.

## Testando

Abra **http://127.0.0.1:8000/docs** no navegador. Lá estão todas as rotas, e dá para testar cada uma pelo botão **Try it out**.

Conta de demonstração:
- E-mail: `demo@ecopoint.com`
- Senha: `eco123`

Para testar as rotas protegidas (extrato, saldo, entregas e resgates):
1. Faça login em `POST /auth/login` e copie o `token` da resposta.
2. Clique em **Authorize** (cadeado no topo da página), cole o token e confirme.

## Vendo o banco de dados

O banco é o arquivo `ecopoint.db`, criado pelo `seed.py`. Para ver as tabelas:
- **VS Code:** instale a extensão **SQLite Viewer** e clique no arquivo `ecopoint.db`.
- **Programa à parte:** [DB Browser for SQLite](https://sqlitebrowser.org/).

## Rotas

| Método | Rota | Protegida | O que faz |
|---|---|---|---|
| GET | `/materiais` | Não | Lista os materiais e os pontos por kg |
| GET | `/recompensas` | Não | Lista os vales-desconto |
| GET | `/ecohubs` | Não | Lista os pontos de coleta |
| POST | `/auth/cadastro` | Não | Cria uma conta (senha guardada em hash) |
| POST | `/auth/login` | Não | Confere e-mail e senha e devolve o token |
| GET | `/auth/me` | Sim | Dados do usuário logado |
| GET | `/movimentacoes` | Sim | Extrato do usuário logado |
| GET | `/saldo` | Sim | Saldo de EcoPoints (soma das movimentações) |
| POST | `/entregas` | Sim | Registra entrega de material; a API calcula os pontos |
| POST | `/resgates` | Sim | Resgata um vale, validando se há saldo suficiente |

## Regras de negócio

- Pontos de uma entrega = peso (kg) x pontos por kg do material.
- Papel 20, Vidro 30, Plástico 50, Metais 80, Alumínio 120 pontos por kg.
- 100 EcoPoints = R$ 1,00.
- O saldo não é guardado: é sempre calculado somando as movimentações do usuário.

## Estrutura

| Arquivo | Responsabilidade |
|---|---|
| `main.py` | Rotas da API |
| `database.py` | Conexão com o banco |
| `models.py` | Tabelas (Material, Recompensa, EcoHub, Usuario, Movimentacao) |
| `seguranca.py` | Hash de senha e token JWT |
| `seed.py` | Dados iniciais do banco |


## Área da cooperativa

Execute `python seed.py` para criar/atualizar os dados demonstrativos. Acesso local de demonstração: `cooperativa@ecopoint.com` / `123456`.

A cooperativa utiliza as rotas protegidas `/cooperativa/entregas` e `/cooperativa/materiais`. O cooperado é localizado pelo e-mail cadastrado no EcoPoint. Os EcoPoints são creditados na conta do cooperado somente após a confirmação do peso. A API impede que uma conta comum utilize essas rotas.

**Importante:** a conta acima é apenas para demonstração acadêmica. Antes de publicar, altere a senha e configure `CHAVE_SECRETA` e `CORS_ORIGINS` no ambiente de hospedagem.

