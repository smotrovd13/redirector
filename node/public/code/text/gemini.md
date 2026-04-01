## Gemini

---

* Отлично справляется с логикой и математикой
* Способен удерживать и обрабатывать большой контекст
* Глубокая интеграция с экосистемой Google [Docs, Drive, Gmail]

```
curl -X POST 'https://ai.redirector.dev/v1/chat/completions' \
  --header 'Content-Type: application/json' \
  --header 'Authorization: Bearer <API_KEY>' \
  --data '{
    "model": "google/gemini-2.5-flash",
    "messages": [{
      "role": "user",
      "content": "Расскажи что такое AI?"
    }]
  }'
```