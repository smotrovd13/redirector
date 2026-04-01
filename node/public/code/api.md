## Начало работы
Для использования необходимо получить Ключ API\
Зарегистрируйтесь и создайте ключ в панели управления

## Базовый URL
Запросы необходимо отправлять через\
https://ai.redirector.dev

```python
client = OpenAI(
  api_key="<API_KEY>",
  base_url="https://ai.redirector.dev/v1"
)
```

## Авторизация
Для выполнения запросов требуется передача ключа в заголовке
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

## VPN & PROXY
Вам не требуется VPN, запросы перенаправляются через сервера в Европе, ответ мы возвращаем вам