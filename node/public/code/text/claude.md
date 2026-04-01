## Claude

---

* Отличается высоким качеством и естественностью языка
* Показывает стабильность в работе и высокую точность в ответах
* Выделяется способностями к созданию и оптимизации программного кода

```
curl -X POST 'https://ai.redirector.dev/v1/chat/completions' \
  --header 'Content-Type: application/json' \
  --header 'Authorization: Bearer <API_KEY>' \
  --data '{
    "model": "anthropic/claude-sonnet-4.5",
    "messages": [{
      "role": "user",
      "content": "Расскажи что такое AI?"
    }]
  }'
```