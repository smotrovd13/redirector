
## Работа с API
Мы принимаем запросы в формате OpenAI и перенаправляем их к различным \
провайдерам LLM

Поддерживаем многомодальный ввод, включая текст, изображения, PDF-файлы, \
аудио и видео

## Маршруты API
| Метод | Path                 | Описание         |
|-------|----------------------|------------------|
| POST  | /v1/embeddings       | Embeddings       |
| POST  | /v1/chat/completions | Генерация текста |


## Ответы в JSON
Вы можете заставить API возвращать данные в строгом соответствии с вашей схемой, для этого требуется запонить параметр **response_format**

```json
"response_format": {
  "type": "json_schema",
  "json_schema": {
    "name": "exchange",
    "strict": true,
    "schema": {
      "type": "object",
      "properties": {
        "currency": {
          "type": "string",
          "description": "Название валюты"
        },
        "rates": {
          "type": "number",
          "description": "Курс валюты в рублях [0.00]"
        }
      },
      "required": [
        "rates",
        "currency"
      ],
      "additionalProperties": false
    }
  }
}
```