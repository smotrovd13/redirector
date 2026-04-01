## OpenAI

---

* Универсальность: творчество, код, анализ, рассуждения
* Наличие инструментов: веб-поиск, генерация изображений, выполнение кода
* Нестандартное мышление: хорошо справляется с задачами, требующими гибкости

```
curl -X POST 'https://ai.redirector.dev/v1/chat/completions' \
  --header 'Content-Type: application/json' \
  --header 'Authorization: Bearer <API_KEY>' \
  --data '{
    "model": "openai/gpt-5-mini",
    "messages": [{
      "role": "user",
      "content": "Расскажи что такое AI?"
    }]
  }'
```