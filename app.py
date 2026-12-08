from flasgger import Swagger
from flask import Flask, jsonify, request

app = Flask(__name__)

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": "API REST para cadastro, listagem, consulta, atualização e exclusão de chamados de suporte em memória.",
        "version": "1.0.0",
    },
}

swagger = Swagger(app, template=swagger_template)

chamados = []
proximo_id = 1


@app.get("/")
def inicio():
    """
    Verificar status da API
    Retorna uma mensagem indicando que a API de chamados está em funcionamento.
    ---
    tags:
      - Status
    responses:
      200:
        description: API em funcionamento
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: "API de chamados em funcionamento"
    """
    return {
        "mensagem": "API de chamados em funcionamento"
    }, 200


@app.post("/chamados")
def criar_chamado():
    """
    Cadastrar um novo chamado
    Cria um chamado em memória com identificador único e status inicial aberto.
    ---
    tags:
      - Chamados
    parameters:
      - name: body
        in: body
        required: true
        description: Dados do chamado a ser cadastrado
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - prioridade
          properties:
            titulo:
              type: string
              example: "Impressora sem conexão"
            descricao:
              type: string
              example: "A impressora do laboratório não aparece na rede."
            solicitante:
              type: string
              example: "Ana"
            prioridade:
              type: string
              example: "media"
    responses:
      201:
        description: Chamado criado com sucesso
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: "Impressora sem conexão"
            descricao:
              type: string
              example: "A impressora do laboratório não aparece na rede."
            solicitante:
              type: string
              example: "Ana"
            prioridade:
              type: string
              example: "media"
            status:
              type: string
              example: "aberto"
    """
    global proximo_id
    dados = request.get_json()

    chamado = {
        "id": proximo_id,
        "titulo": dados["titulo"],
        "descricao": dados["descricao"],
        "solicitante": dados["solicitante"],
        "prioridade": dados["prioridade"],
        "status": "aberto",
    }

    chamados.append(chamado)
    proximo_id += 1

    return chamado, 201


@app.get("/chamados")
def listar_chamados():
    """
    Listar todos os chamados
    Retorna um array JSON com todos os chamados cadastrados em memória ou uma lista vazia quando não houver registros.
    ---
    tags:
      - Chamados
    responses:
      200:
        description: Lista de chamados retornada com sucesso
        schema:
          type: array
          items:
            type: object
            properties:
              id:
                type: integer
                example: 1
              titulo:
                type: string
                example: "Impressora sem conexão"
              descricao:
                type: string
                example: "A impressora do laboratório não aparece na rede."
              solicitante:
                type: string
                example: "Ana"
              prioridade:
                type: string
                example: "media"
              status:
                type: string
                example: "aberto"
    """
    return jsonify(chamados), 200


@app.get("/chamados/<int:id>")
def obter_chamado(id):
    """
    Consultar chamado por ID
    Retorna os dados do chamado correspondente ao identificador informado no caminho.
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador único do chamado
    responses:
      200:
        description: Chamado encontrado
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: "Impressora sem conexão"
            descricao:
              type: string
              example: "A impressora do laboratório não aparece na rede."
            solicitante:
              type: string
              example: "Ana"
            prioridade:
              type: string
              example: "media"
            status:
              type: string
              example: "aberto"
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: "Chamado não encontrado"
    """
    for chamado in chamados:
        if chamado["id"] == id:
            return chamado, 200

    return {
        "mensagem": "Chamado não encontrado"
    }, 404


@app.put("/chamados/<int:id>")
def atualizar_chamado(id):
    """
    Atualizar chamado por ID
    Atualiza os campos editáveis de um chamado existente preservando o seu identificador.
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador único do chamado
      - name: body
        in: body
        required: true
        description: Novos dados do chamado
        schema:
          type: object
          required:
            - titulo
            - descricao
            - solicitante
            - status
            - prioridade
          properties:
            titulo:
              type: string
              example: "Impressora sem conexão na rede Wi-Fi"
            descricao:
              type: string
              example: "Cabo de rede verificado, problema persiste no Wi-Fi."
            solicitante:
              type: string
              example: "Ana"
            status:
              type: string
              example: "em_andamento"
            prioridade:
              type: string
              example: "alta"
    responses:
      200:
        description: Chamado atualizado com sucesso
        schema:
          type: object
          properties:
            id:
              type: integer
              example: 1
            titulo:
              type: string
              example: "Impressora sem conexão na rede Wi-Fi"
            descricao:
              type: string
              example: "Cabo de rede verificado, problema persiste no Wi-Fi."
            solicitante:
              type: string
              example: "Ana"
            status:
              type: string
              example: "em_andamento"
            prioridade:
              type: string
              example: "alta"
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: "Chamado não encontrado"
    """
    dados = request.get_json()

    for chamado in chamados:
        if chamado["id"] == id:
            chamado["titulo"] = dados["titulo"]
            chamado["descricao"] = dados["descricao"]
            chamado["solicitante"] = dados["solicitante"]
            chamado["status"] = dados["status"]
            chamado["prioridade"] = dados["prioridade"]
            return chamado, 200

    return {
        "mensagem": "Chamado não encontrado"
    }, 404


@app.delete("/chamados/<int:id>")
def excluir_chamado(id):
    """
    Excluir chamado por ID
    Remove o chamado correspondente ao identificador informado em memória.
    ---
    tags:
      - Chamados
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: Identificador único do chamado
    responses:
      204:
        description: Chamado removido com sucesso (sem corpo na resposta)
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: "Chamado não encontrado"
    """
    for indice, chamado in enumerate(chamados):
        if chamado["id"] == id:
            chamados.pop(indice)
            return "", 204

    return {
        "mensagem": "Chamado não encontrado"
    }, 404