# API de Chamados-ADS

**Estudante:** Linderval Moura Matias

## Objetivo do Projeto
Desenvolver a API REST de chamados ADS em Python com Flask, implementando o cadastro, a listagem e a consulta de chamados por identificador com armazenamento em memória.

## Instalação das Dependências
Com o gerenciador de pacotes `uv` instalado (`pip install uv`), execute o comando abaixo na raiz do repositório para criar o ambiente virtual e instalar as dependências exatas definidas no `uv.lock`:

```bash
uv sync --locked
```

## Como executar a aplicação
Para iniciar o servidor Flask no ambiente de desenvolvimento (Codespaces), execute:

```bash
uv run flask --app app run --host=0.0.0.0 --port=5000
```

## Documentação da API (Flasgger / Swagger 2.0)
Com a aplicação em execução, a documentação interativa e a especificação podem ser acessadas em:

* **Swagger UI:** `http://localhost:5000/apidocs/`
* **Especificação OpenAPI/Swagger JSON:** `http://localhost:5000/apispec_1.json`

## Endpoints Disponíveis

* `GET /` — Verifica o status de funcionamento da API (HTTP `200`).
* `GET /chamados` — Lista todos os chamados cadastrados ou retorna `[]` quando não há registros (HTTP `200`).
* `POST /chamados` — Cadastra um novo chamado em memória com status inicial `"aberto"` (HTTP `201`).
* `DELETE /chamados/{id}` — Remove o chamado pelo identificador (HTTP `204` sem corpo ou `404`).
* `GET /chamados/{id}` — Consulta um chamado específico pelo seu identificador (HTTP `200` ou `404`).
* `PUT /chamados/{id}` — Atualiza `titulo`, `descricao`, `solicitante`, `status` e `prioridade` preservando o `id` (HTTP `200` ou `404`).

## Testes Manuais
Os resultados da execução do roteiro de testes do CRUD pela Swagger UI estão registrados no arquivo [`TESTES.md`](./TESTES.md).