
```python
from openai import OpenAI

client = OpenAI(
  api_key="<API_KEY>",
  base_url="https://ai.redirector.dev/v1"
)

completion = client.chat.completions.create(
  model="openai/gpt-5-mini",
  messages=[{
    "role": "user",
    "content": [{
      "type": "text",
      "text": "Расскажи что такое AI?"
    }]
  }]
)
content = completion.choices[0].message.content
```