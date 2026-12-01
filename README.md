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

## Endpoints Disponíveis

* `GET /` — Verifica o status de funcionamento da API (retorna HTTP `200`).
* `POST /chamados` — Cadastra um novo chamado em memória com status inicial `"aberto"` (retorna HTTP `201`).
* `GET /chamados` — Lista todos os chamados cadastrados ou `[]` caso não existam registros (retorna HTTP `200`).
* `GET /chamados/{id}` — Consulta um chamado específico pelo seu identificador (retorna HTTP `200` se encontrado ou `404` caso não exista).

## Exemplo de Cadastro (`POST /chamados`)
Com a aplicação em execução, envie uma requisição `POST` para `http://localhost:5000/chamados` com o corpo em JSON:

```bash
curl -i -X POST http://localhost:5000/chamados \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Impressora sem conexão",
    "descricao": "A impressora do laboratório não aparece na rede.",
    "solicitante": "Ana",
    "prioridade": "media"
  }'
```

A resposta esperada possui status HTTP `201 Created`, cabeçalho `Content-Type: application/json` e o seguinte corpo JSON:

```json
{
  "id": 1,
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media",
  "status": "aberto"
}
```