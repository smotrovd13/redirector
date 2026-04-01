## Gemini Embedding

---

**Преимущества**
* Поддерживает
	*	text → embedding
	*	image → embedding
* Предназначена больше как универсальная модель

**Недостатки**
  * Малое контекстное окно [2048 токенов]
  * Качество поиска часто уступает text-embedding-3-large

```
curl -X POST 'https://ai.redirector.dev/v1/embeddings' \
  --header 'Content-Type: application/json' \
  --header 'Authorization: Bearer <API_KEY>' \
  --data '{
    "model": "google/gemini-embedding-001",
    "input": "Расскажи что такое AI?"
  }'
```