
import json
import urllib.request
import urllib.error
from concurrent.futures import ThreadPoolExecutor
from threading import Barrier
from getpass import getpass

API_URL = "http://127.0.0.1:8000"
EMAIL_USUARIO = "pedro.teste@ecopoint.com"
EMAIL_COOPERATIVA = "cooperativa@ecopoint.com"
PESO = 10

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


def login(email):
    senha = getpass(f"Digite a senha de {email}: ")

    status, resposta = requisicao(
        "/auth/login",
        "POST",
        {"email": email, "senha": senha}
    )

    if status != 200:
        raise RuntimeError(f"Falha no login: {resposta}")

    return resposta["token"]


def confirmar_entrega(numero, entrega_id, token):
    barreira.wait(timeout=10)

    status, resposta = requisicao(
        f"/cooperativa/entregas/{entrega_id}/confirmar",
        "PATCH",
        {"peso_confirmado": PESO},
        token
    )

    return numero, status, resposta


def main():
    print("=" * 55)
    print("ECOPOINT - TESTE DE CONFIRMACOES SIMULTANEAS")
    print("=" * 55)

    token_usuario = login(EMAIL_USUARIO)
    token_cooperativa = login(EMAIL_COOPERATIVA)

    print("\nLogins realizados com sucesso!")

    status, dados = requisicao(
        "/saldo",
        token=token_usuario
    )

    if status != 200:
        print("Erro ao consultar saldo:", dados)
        return

    saldo_inicial = dados["saldo"]

    print(f"Saldo inicial: {saldo_inicial} EcoPoints")

    if saldo_inicial != 400:
        print("Teste cancelado: saldo inicial diferente de 400.")
        return

    status, entregas = requisicao(
        "/cooperativa/entregas",
        token=token_cooperativa
    )

    if status != 200:
        print("Erro ao consultar entregas:", entregas)
        return

    pendentes = [
        entrega for entrega in entregas
        if entrega["status"].lower() == "pendente"
        and entrega["cooperado_email"].lower() == EMAIL_USUARIO
        and entrega["material"].lower() == "vidro"
        and float(entrega["peso"]) == PESO
    ]

    if len(pendentes) != 1:
        print("Teste cancelado: entrega pendente nao identificada de forma unica.")
        return

    entrega_id = pendentes[0]["id"]

    print(f"\nEntrega encontrada: ID {entrega_id}")
    print("Material: Vidro")
    print(f"Peso: {PESO} kg")

    print("\nEnviando duas confirmacoes simultaneas...")

    with ThreadPoolExecutor(max_workers=2) as executor:
        tarefas = [
            executor.submit(
                confirmar_entrega, 1, entrega_id, token_cooperativa
            ),
            executor.submit(
                confirmar_entrega, 2, entrega_id, token_cooperativa
            )
        ]

        resultados = [tarefa.result() for tarefa in tarefas]

    for numero, codigo, resposta in resultados:
        print(f"\nRequisicao {numero}")
        print(f"Status HTTP: {codigo}")
        print(f"Resposta: {resposta}")

    status, dados = requisicao(
        "/saldo",
        token=token_usuario
    )

    if status != 200:
        print("Erro ao consultar saldo final:", dados)
        return

    saldo_final = dados["saldo"]

    codigos = sorted(
        resultado[1] for resultado in resultados
    )

    print("\n" + "=" * 55)
    print(f"Saldo inicial: {saldo_inicial}")
    print(f"Saldo final: {saldo_final}")
    print(f"Pontos creditados: {saldo_final - saldo_inicial}")

    if codigos == [200, 409] and saldo_final == 700:
        print("RESULTADO: TESTE APROVADO!")
    else:
        print("RESULTADO: TESTE NAO APROVADO!")

    print("=" * 55)


if __name__ == "__main__":
    main()
