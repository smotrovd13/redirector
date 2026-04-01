## OpenAI Embedding

---

**Преимущества**
* Поддерживает
	*	text → embedding
* Модель оптимизирована для:
	* RAG
	*	Кластеризацию
	*	Категоризацию
  *	Семантический поиск
* Большое контекстное окно [8192 токенов]

```
curl -X POST 'https://ai.redirector.dev/v1/embeddings' \
  --header 'Content-Type: application/json' \
  --header 'Authorization: Bearer <API_KEY>' \
  --data '{
    "model": "openai/text-embedding-3-large",
    "input": "Расскажи что такое AI?"
  }'
```