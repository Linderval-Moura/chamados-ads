from flask import Flask, jsonify, request

app = Flask(__name__)

chamados = []
proximo_id = 1


@app.get("/")
def inicio():
    return {
        "mensagem": "API de chamados em funcionamento"
    }


@app.post("/chamados")
def criar_chamado():
    global proximo_id
    dados = request.get_json()

    chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto"
    }

    chamados.append(chamado)
    proximo_id += 1

    return chamado, 201


@app.get("/chamados")
def listar_chamados():
    return jsonify(chamados), 200


@app.get("/chamados/<int:id>")
def obter_chamado(id):
    for chamado in chamados:
        if chamado["id"] == id:
            return chamado, 200

    return {
        "mensagem": "Chamado não encontrado"
    }, 404