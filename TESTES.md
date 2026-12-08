# Registro de Testes Manuais do CRUD (Swagger UI)

**Estudante:** Linderval Moura Matias  
**Ambiente:** Servidor Flask recém-iniciado (`http://localhost:5000/apidocs/`)

---

## Passo 1 — Listar sem registros
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** Status `200` e array JSON vazio (`[]`).
* **Status e resultado observados:** Status `200 OK`, corpo `[]`.
* **Status do teste:** Sucesso

---

## Passo 2 — Cadastrar dois chamados diferentes
* **Operação executada:** `POST /chamados` (duas requisições)
* **JSON enviado (1º chamado):**
```json
{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}
```
* **JSON enviado (2º chamado):**
```json
{
  "titulo": "Projetor sem sinal",
  "descricao": "O projetor da sala 04 não reconhece o cabo HDMI.",
  "solicitante": "Carlos",
  "prioridade": "alta"
}
```
* **Resultado esperado:** Status `201` em ambos, com IDs distintos e status inicial `"aberto"`.
* **Status e resultado observados:**
  * 1º cadastro: Status `201 Created`, retornado com `"id": 1` e `"status": "aberto"`.
  * 2º cadastro: Status `201 Created`, retornado com `"id": 2` e `"status": "aberto"`.
* **Status do teste:** Sucesso

---

## Passo 3 — Listar os chamados
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** Status `200` com os dois registros cadastrados.
* **Status e resultado observados:** Status `200 OK`, retornando o array JSON com os chamados de `id` `1` e `2`.
* **Status do teste:** Sucesso

---

## Passo 4 — Consultar cada chamado pelo ID
* **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
* **Resultado esperado:** Status `200` e os dados correspondentes a cada ID.
* **Status e resultado observados:**
  * `GET /chamados/1`: Status `200 OK`, retornando o chamado `"Impressora sem conexão"`.
  * `GET /chamados/2`: Status `200 OK`, retornando o chamado `"Projetor sem sinal"`.
* **Status do teste:** Sucesso

---

## Passo 5 — Atualizar o primeiro chamado
* **Operação executada:** `PUT /chamados/1`
* **JSON enviado:**
```json
{
  "titulo": "Impressora sem conexão na rede Wi-Fi",
  "descricao": "Cabo de rede verificado, problema persiste no Wi-Fi.",
  "solicitante": "Ana",
  "status": "em_andamento",
  "prioridade": "alta"
}
```
* **Resultado esperado:** Status `200`, mesmo `id` (`1`) e campos atualizados.
* **Status e resultado observados:** Status `200 OK`, retornado com `"id": 1`, `"status": "em_andamento"`, `"prioridade": "alta"` e demais campos atualizados.
* **Status do teste:** Sucesso

---

## Passo 6 — Consultar os dois chamados novamente
* **Operação executada:** `GET /chamados/1` e `GET /chamados/2`
* **Resultado esperado:** Primeiro chamado atualizado e segundo chamado preservado.
* **Status e resultado observados:**
  * `GET /chamados/1`: Status `200 OK` com os dados atualizados do Passo 5.
  * `GET /chamados/2`: Status `200 OK` com os dados originais inalterados (`"Projetor sem sinal"`, `"status": "aberto"`).
* **Status do teste:** Sucesso

---

## Passo 7 — Excluir o primeiro chamado
* **Operação executada:** `DELETE /chamados/1`
* **Resultado esperado:** Status `204`, sem corpo na resposta.
* **Status e resultado observados:** Status `204 No Content`, corpo vazio.
* **Status do teste:** Sucesso

---

## Passo 8 — Consultar o chamado excluído
* **Operação executada:** `GET /chamados/1`
* **Resultado esperado:** Status `404` e mensagem JSON informando que não foi encontrado.
* **Status e resultado observados:** Status `404 Not Found`, corpo `{"mensagem": "Chamado não encontrado"}`.
* **Status do teste:** Sucesso

---

## Passo 9 — Listar novamente
* **Operação executada:** `GET /chamados`
* **Resultado esperado:** Status `200` contendo apenas o segundo chamado.
* **Status e resultado observados:** Status `200 OK`, retornando o array JSON contendo somente o chamado de `id` `2`.
* **Status do teste:** Sucesso

---

## Passo 10 — Atualizar e excluir um ID inexistente
* **Operação executada:** `PUT /chamados/999` e `DELETE /chamados/999`
* **JSON enviado no `PUT /chamados/999`:**
```json
{
  "titulo": "Chamado inexistente",
  "descricao": "Teste de atualização com ID inválido.",
  "solicitante": "Teste",
  "status": "fechado",
  "prioridade": "baixa"
}
```
* **Resultado esperado:** Status `404` em ambas as operações, sem alterar os registros existentes.
* **Status e resultado observados:**
  * `PUT /chamados/999`: Status `404 Not Found`, corpo `{"mensagem": "Chamado não encontrado"}`.
  * `DELETE /chamados/999`: Status `404 Not Found`, corpo `{"mensagem": "Chamado não encontrado"}`.
  * Verificação posterior com `GET /chamados` confirmou o chamado de `id` `2` intacto.
* **Status do teste:** Sucesso