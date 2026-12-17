# Registro de Testes — CRUD Persistido em SQLite

**Estudante:** Linderval Moura Matias  
**Ambiente:** Flask + SQLite (`instance/chamados.sqlite`) testado via Swagger UI (`http://localhost:5000/apidocs/`)

> **Observação sobre IDs:** Os testes utilizam dinamicamente os identificadores retornados pelo SQLite no momento do cadastro (`<ID_1>` e `<ID_2>`), sem pressupor que a numeração começará em `1`.

---

## Cenário 1 — Listagem inicial com banco vazio
* **Operação executada:** `GET /chamados` (após `uv run flask --app app init-db`)
* **Resultado esperado:** Status `200` e array JSON vazio (`[]`).
* **Status e resultado observados:** Status `200 OK`, corpo `[]`.
* **Status do teste:** Sucesso

---

## Cenário 2 — Cadastro, reinício da API e consulta persistida
* **Operações executadas:** `POST /chamados` (dois cadastros), reinicialização do processo Flask e consulta via `GET /chamados/<ID_1>` e `GET /chamados`.
* **JSON enviado (1º chamado — `<ID_1>`):**
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
* **JSON enviado (2º chamado — `<ID_2>`):**
```json
{
  "titulo": "Falha no acesso ao AVA",
  "descricao": "Erro ao autenticar na plataforma da disciplina.",
  "solicitante": "Bruno",
  "prioridade": "alta"
}
```
* **Resultado esperado:** Status `201` em ambos os cadastros com IDs distintos e `status` inicial `"aberto"`. Após reiniciar a API, ambos os registros continuam disponíveis no SQLite com status `200`.
* **Status e resultado observados:**
  * 1º `POST /chamados`: Status `201 Created`, retornado com `"id": <ID_1>` e `"status": "aberto"`.
  * 2º `POST /chamados`: Status `201 Created`, retornado com `"id": <ID_2>` e `"status": "aberto"`.
  * Após reiniciar o servidor Flask: `GET /chamados/<ID_1>` retornou `200 OK` com os dados exatos do 1º chamado, e `GET /chamados` retornou `200 OK` com os dois registros.
* **Status do teste:** Sucesso

---

## Cenário 3 — Reinicialização do banco sem apagar registros existentes
* **Operação executada:** Execução de `uv run flask --app app init-db` com registros já cadastrados, seguida de `GET /chamados`.
* **Resultado esperado:** Comando concluído sem erro e registros existentes preservados.
* **Status e resultado observados:** Mensagem `Banco de dados inicializado.` e `GET /chamados` retornando `200 OK` com `<ID_1>` e `<ID_2>` intactos.
* **Status do teste:** Sucesso

---

## Cenário 4 — Atualização, reinício da API e isolamento dos demais registros
* **Operações executadas:** `PUT /chamados/<ID_1>`, reinicialização do processo Flask e consultas via `GET /chamados/<ID_1>` e `GET /chamados/<ID_2>`.
* **JSON enviado no `PUT /chamados/<ID_1>`:**
```json
{
  "titulo": "Impressora revisada",
  "descricao": "Equipamento reconectado e funcionando normalmente.",
  "solicitante": "Ana",
  "prioridade": "baixa",
  "status": "fechado"
}
```
* **Resultado esperado:** Status `200` preservando `<ID_1>` com os dados atualizados. Após reiniciar a API, `<ID_1>` mantém os novos dados e `<ID_2>` permanece inalterado.
* **Status e resultado observados:**
  * `PUT /chamados/<ID_1>`: Status `200 OK` com `"id": <ID_1>`, `"titulo": "Impressora revisada"`, `"prioridade": "baixa"` e `"status": "fechado"`.
  * Após reiniciar o servidor Flask: `GET /chamados/<ID_1>` retornou `200 OK` com os dados atualizados; `GET /chamados/<ID_2>` retornou `200 OK` com os dados originais preservados (`"Falha no acesso ao AVA"`, `"status": "aberto"`).
* **Status do teste:** Sucesso

---

## Cenário 5 — Exclusão, reinício da API e confirmação de remoção
* **Operações executadas:** `DELETE /chamados/<ID_1>`, reinicialização do processo Flask e consultas via `GET /chamados/<ID_1>` e `GET /chamados`.
* **Resultado esperado:** Status `204` sem corpo na exclusão. Após reiniciar a API, `GET /chamados/<ID_1>` retorna `404` com mensagem JSON, e `<ID_2>` continua preservado.
* **Status e resultado observados:**
  * `DELETE /chamados/<ID_1>`: Status `204 No Content`, corpo vazio.
  * Após reiniciar o servidor Flask: `GET /chamados/<ID_1>` retornou `404 Not Found` com `{"mensagem": "Chamado não encontrado"}`; `GET /chamados` retornou `200 OK` contendo apenas `<ID_2>`.
* **Status do teste:** Sucesso

---

## Cenário 6 — Operações em ID inexistente
* **Operações executadas:** `GET /chamados/9999`, `PUT /chamados/9999` e `DELETE /chamados/9999`.
* **JSON enviado no `PUT /chamados/9999`:**
```json
{
  "titulo": "Chamado inexistente",
  "descricao": "Teste de atualização para identificador não cadastrado.",
  "solicitante": "Teste",
  "prioridade": "baixa",
  "status": "fechado"
}
```
* **Resultado esperado:** Status `404` com mensagem JSON em todas as operações, sem alterar os registros existentes.
* **Status e resultado observados:**
  * `GET /chamados/9999`: Status `404 Not Found`, corpo `{"mensagem": "Chamado não encontrado"}`.
  * `PUT /chamados/9999`: Status `404 Not Found`, corpo `{"mensagem": "Chamado não encontrado"}`.
  * `DELETE /chamados/9999`: Status `404 Not Found`, corpo `{"mensagem": "Chamado não encontrado"}`.
  * `GET /chamados` confirmou `<ID_2>` preservado.
* **Status do teste:** Sucesso

---

## Cenário 7 — Validação de entrada inválida
* **Operação executada:** `POST /chamados` com campo `titulo` vazio (`""`).
* **JSON enviado:**
```json
{
  "titulo": "   ",
  "descricao": "Teste de validação.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
* **Resultado esperado:** Status `400` com mensagem JSON explicando o erro de validação, sem inserir registro no banco.
* **Status e resultado observados:** Status `400 Bad Request`, corpo `{"mensagem": "O campo 'titulo' é obrigatório e deve ser um texto não vazio."}`.
* **Status do teste:** Sucesso