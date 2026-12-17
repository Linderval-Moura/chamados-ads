# API de Chamados-ADS

**Estudante:** Linderval Moura Matias

## Objetivo do Projeto
API REST de chamados de suporte desenvolvida em Python com Flask, persistência de dados em banco SQLite e documentação interativa com Flasgger (Swagger 2.0).

## Requisitos
* Python 3.12+
* Gerenciador de pacotes e ambientes [`uv`](https://docs.astral.sh/uv/)

## Instalação das Dependências
Clone o repositório e execute o comando abaixo na raiz do projeto para criar o ambiente virtual `.venv` e instalar as dependências exatas registradas no `uv.lock`:

```bash
uv sync --locked
```

## Inicialização do Banco de Dados (SQLite)
Antes de iniciar a API pela primeira vez, inicialize o banco de dados local (`instance/chamados.sqlite`) a partir do arquivo `schema.sql`:

```bash
uv run flask --app app init-db
```

Esse comando cria a pasta `instance/` e a tabela `chamados` caso ainda não existam, preservando os registros de um banco já inicializado.

## Como Executar a Aplicação
Para iniciar o servidor Flask:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Documentação da API (Swagger / Flasgger)
Com a aplicação em execução, acesse:

* **Swagger UI:** `http://localhost:5000/apidocs/`
* **Especificação Swagger JSON:** `http://localhost:5000/apispec_1.json`

## Endpoints Disponíveis
* `GET /` — Verifica o status de funcionamento da API (HTTP `200`).
* `POST /chamados` — Cadastra um novo chamado no SQLite com status inicial `"aberto"` (HTTP `201` ou `400`).
* `GET /chamados` — Lista todos os chamados cadastrados ordenados por ID ou retorna `[]` (HTTP `200`).
* `GET /chamados/{id}` — Consulta um chamado específico pelo ID (HTTP `200` ou `404`).
* `PUT /chamados/{id}` — Atualiza título, descrição, solicitante, prioridade e status preservando o ID (HTTP `200`, `400` ou `404`).
* `DELETE /chamados/{id}` — Exclui um chamado do banco (HTTP `204` sem corpo ou `404`).

## Exemplos de JSON

### Cadastro (`POST /chamados`)
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```

### Atualização (`PUT /chamados/{id}`)
```json
{
  "titulo": "Impressora revisada",
  "descricao": "Equipamento reconectado e funcionando normalmente.",
  "solicitante": "Ana",
  "prioridade": "baixa",
  "status": "fechado"
}
```

## Testes de Persistência
O roteiro e os resultados dos testes de CRUD e persistência após reinicializações da API estão registrados no arquivo [`TESTES.md`](./TESTES.md).