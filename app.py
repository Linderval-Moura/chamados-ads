import os

from flasgger import Swagger
from flask import Flask, jsonify, request

import db

app = Flask(__name__)
app.config.from_mapping(
    DATABASE=os.path.join(app.instance_path, "chamados.sqlite"),
)

db.init_app(app)

swagger_template = {
    "swagger": "2.0",
    "info": {
        "title": "API de Chamados de Suporte",
        "description": "API REST para cadastro, listagem, consulta, atualização e exclusão de chamados de suporte com persistência em SQLite.",
        "version": "2.0.0",
    },
}

swagger = Swagger(app, template=swagger_template)


def validar_chamado(dados, campos_obrigatorios):
    if not isinstance(dados, dict):
        return None, "O corpo da requisição deve ser um objeto JSON válido."

    dados_validados = {}
    for campo in campos_obrigatorios:
        valor = dados.get(campo)
        if not isinstance(valor, str) or not valor.strip():
            return None, f"O campo '{campo}' é obrigatório e deve ser um texto não vazio."
        dados_validados[campo] = valor.strip()

    return dados_validados, None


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
    Persiste um novo chamado no SQLite com identificador gerado automaticamente e status inicial aberto.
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
      400:
        description: Dados inválidos ou campos obrigatórios ausentes
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: "O campo 'titulo' é obrigatório e deve ser um texto não vazio."
    """
    dados, erro = validar_chamado(
        request.get_json(silent=True),
        ["titulo", "descricao", "solicitante", "prioridade"],
    )
    if erro:
        return {"mensagem": erro}, 400

    conexao = db.get_db()
    with conexao:
        cursor = conexao.execute(
            """
            INSERT INTO chamados (titulo, descricao, solicitante, prioridade)
            VALUES (?, ?, ?, ?)
            """,
            (
                dados["titulo"],
                dados["descricao"],
                dados["solicitante"],
                dados["prioridade"],
            ),
        )
        chamado_id = cursor.lastrowid

    chamado = conexao.execute(
        """
        SELECT id, titulo, descricao, solicitante, prioridade, status
        FROM chamados
        WHERE id = ?
        """,
        (chamado_id,),
    ).fetchone()

    return dict(chamado), 201


@app.get("/chamados")
def listar_chamados():
    """
    Listar todos os chamados
    Consulta o banco SQLite e retorna todos os chamados cadastrados ordenados por ID, ou [] quando não houver registros.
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
    conexao = db.get_db()
    linhas = conexao.execute(
        """
        SELECT id, titulo, descricao, solicitante, prioridade, status
        FROM chamados
        ORDER BY id
        """
    ).fetchall()

    return jsonify([dict(linha) for linha in linhas]), 200


@app.get("/chamados/<int:id>")
def obter_chamado(id):
    """
    Consultar chamado por ID
    Retorna os dados do chamado armazenado no SQLite correspondente ao identificador informado.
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
    conexao = db.get_db()
    chamado = conexao.execute(
        """
        SELECT id, titulo, descricao, solicitante, prioridade, status
        FROM chamados
        WHERE id = ?
        """,
        (id,),
    ).fetchone()

    if chamado is None:
        return {"mensagem": "Chamado não encontrado"}, 404

    return dict(chamado), 200


@app.put("/chamados/<int:id>")
def atualizar_chamado(id):
    """
    Atualizar chamado por ID
    Atualiza os campos editáveis de um chamado existente no SQLite preservando o seu identificador.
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
            - prioridade
            - status
          properties:
            titulo:
              type: string
              example: "Impressora revisada"
            descricao:
              type: string
              example: "Equipamento reconectado e funcionando normalmente."
            solicitante:
              type: string
              example: "Ana"
            prioridade:
              type: string
              example: "baixa"
            status:
              type: string
              example: "fechado"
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
              example: "Impressora revisada"
            descricao:
              type: string
              example: "Equipamento reconectado e funcionando normalmente."
            solicitante:
              type: string
              example: "Ana"
            prioridade:
              type: string
              example: "baixa"
            status:
              type: string
              example: "fechado"
      400:
        description: Dados inválidos ou campos obrigatórios ausentes
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: "O campo 'status' é obrigatório e deve ser um texto não vazio."
      404:
        description: Chamado não encontrado
        schema:
          type: object
          properties:
            mensagem:
              type: string
              example: "Chamado não encontrado"
    """
    dados, erro = validar_chamado(
        request.get_json(silent=True),
        ["titulo", "descricao", "solicitante", "prioridade", "status"],
    )
    if erro:
        return {"mensagem": erro}, 400

    conexao = db.get_db()
    with conexao:
        cursor = conexao.execute(
            """
            UPDATE chamados
            SET titulo = ?, descricao = ?, solicitante = ?, prioridade = ?, status = ?
            WHERE id = ?
            """,
            (
                dados["titulo"],
                dados["descricao"],
                dados["solicitante"],
                dados["prioridade"],
                dados["status"],
                id,
            ),
        )

    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

    chamado = conexao.execute(
        """
        SELECT id, titulo, descricao, solicitante, prioridade, status
        FROM chamados
        WHERE id = ?
        """,
        (id,),
    ).fetchone()

    return dict(chamado), 200


@app.delete("/chamados/<int:id>")
def excluir_chamado(id):
    """
    Excluir chamado por ID
    Remove do SQLite o chamado correspondente ao identificador informado.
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
    conexao = db.get_db()
    with conexao:
        cursor = conexao.execute(
            "DELETE FROM chamados WHERE id = ?",
            (id,),
        )

    if cursor.rowcount == 0:
        return {"mensagem": "Chamado não encontrado"}, 404

    return "", 204