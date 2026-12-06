
import json
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from getpass import getpass

API_URL = "http://127.0.0.1:8000"
EMAIL = "pedro.teste@ecopoint.com"
RECOMPENSA_ID = 1

barreira = Barrier(2)


def requisicao(rota, metodo="GET", dados=None, token=None):
    headers = {"Content-Type": "application/json"}

    if token:
        headers["Authorization"] = f"Bearer {token}"

    corpo = json.dumps(dados).encode() if dados is not None else None

    req = urllib.request.Request(
        API_URL + rota,
        data=corpo,
        headers=headers,
        method=metodo
    )

    try:
        with urllib.request.urlopen(req, timeout=30) as resposta:
            return resposta.status, json.loads(resposta.read())

    except urllib.error.HTTPError as erro:
        return erro.code, json.loads(erro.read())


def realizar_resgate(numero, token):
    barreira.wait(timeout=10)

    status, resposta = requisicao(
        "/resgates",
        "POST",
        {"recompensa_id": RECOMPENSA_ID},
        token
    )

    return numero, status, resposta


def main():
    print("=" * 50)
    print("ECOPOINT - TESTE DE RESGATES SIMULTANEOS")
    print("=" * 50)

    senha = getpass("Digite a senha do Pedro Teste: ")

    status, login = requisicao(
        "/auth/login",
        "POST",
        {"email": EMAIL, "senha": senha}
    )

    if status != 200:
        print("Falha no login:", login)
        return

    token = login["token"]
    print("\nLogin realizado com sucesso!")

    status, dados = requisicao("/saldo", token=token)

    if status != 200:
        print("Erro ao consultar saldo:", dados)
        return

    saldo_inicial = dados["saldo"]

    print(f"Saldo inicial: {saldo_inicial} EcoPoints")

    if saldo_inicial != 900:
        print("Teste cancelado: o saldo inicial deve ser 900.")
        return

    print("\nEnviando dois resgates simultaneos...")

    with ThreadPoolExecutor(max_workers=2) as executor:
        tarefas = [
            executor.submit(realizar_resgate, 1, token),
            executor.submit(realizar_resgate, 2, token)
        ]

        resultados = [tarefa.result() for tarefa in tarefas]

    for numero, codigo, resposta in resultados:
        print(f"\nRequisicao {numero}")
        print(f"Status HTTP: {codigo}")
        print(f"Resposta: {resposta}")

    status, dados = requisicao("/saldo", token=token)

    if status != 200:
        print("Erro ao consultar saldo final:", dados)
        return

    saldo_final = dados["saldo"]

    print("\n" + "=" * 50)
    print(f"Saldo inicial: {saldo_inicial}")
    print(f"Saldo final: {saldo_final}")

    codigos = sorted(resultado[1] for resultado in resultados)

    if codigos == [201, 400] and saldo_final == 400:
        print("RESULTADO: TESTE APROVADO!")
    else:
        print("RESULTADO: TESTE NAO APROVADO!")

    print("=" * 50)


if __name__ == "__main__":
    main()
