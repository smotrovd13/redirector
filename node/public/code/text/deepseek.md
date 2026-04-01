## DeepSeek

---

*	Сильная в формальной логике, размышлениях «шаг за шагом»
*	Достойные показатели в программировании и технических дисциплинах
*	Производительность при низкой цене — лучший показатель цена/качество

```
curl -X POST 'https://ai.redirector.dev/v1/chat/completions' \
  --header 'Content-Type: application/json' \
  --header 'Authorization: Bearer <API_KEY>' \
  --data '{
    "model": "deepseek/deepseek-chat-v3.1",
    "messages": [{
      "role": "user",
      "content": "Расскажи что такое AI?"
    }]
  }'
```