from glom import *
from orjson import *

from models import *
from routers import *

from config import db
from config import env

from typing import Dict
from httpx import AsyncClient

from models.keys import Keys
from models.transactions import Transactions

class AIServices:

  client = AsyncClient(
    timeout = None
  )

  ##################

  async def get_url(self, request: Request) -> str:
    host = "https://openrouter.ai"
    if request.url.path == "/v1/embeddings":
      host = "https://openrouter.codelogs.workers.dev"
    return f"{host}/api{request.url.path}"
  
  async def get_json(self, request: Request) -> dict:
    try:
      body = await \
      request.json()

      body.update({
        "stream_options": {
          "include_usage": True
        }
      })

      return body
    except:
      raise HTTPException(
        status_code=400
      )

  async def get_model(self, request: Request) -> str:
    model = glom(
      await request.json(),
      "model", default=None
    )

    if model not in env.models_ai:
      raise HTTPException(
        status_code=400
      )
    
    return model
  
  async def get_method(self, request: Request) -> str:
    return f"{request.method}"
  
  async def get_headers(self, request: Request) -> dict:
    return {
      "content-type": "application/json",
      "authorization": f"Bearer {env.openrouter_key}"
    }

  async def get_metadata(self, request: Request) -> dict:
    return {
      "url": await self.get_url(request),
      "json": await self.get_json(request),
      "method": await self.get_method(request),
      "headers": await self.get_headers(request),
    }

  async def get_is_stream(self, request: Request) -> bool:
    return glom(
      await request.json(),
      "stream", default=False
    )

  ##################

  async def get_response(self, db: db, key: Keys, request: Request):
    meta = await self \
    .get_metadata(request)

    await self.get_model(
      request
    )

    http = await \
    self.client.request(
      **meta
    )
    data: dict = http.json()

    if http.is_error:
      raise HTTPException(
        http.status_code
      )

    await self.db_transaction(
      db, key, data, request
    )

    return data

  async def get_streaming(self, db: db, key: Keys, request: Request):
    data = dict()

    meta = await self \
    .get_metadata(request)

    await self.get_model(
      request
    )

    async with self.client \
    .stream(**meta) as http:
      
      if http.is_error:
        raise HTTPException(
          http.status_code
        )

      async for chunk in \
        http.aiter_bytes():

        yield chunk

        if b'"usage"' in chunk:
          try:
            decode = chunk.decode()
            for row in decode.splitlines():
              
              if row.startswith(
                "data: "
              ):
                value = loads(
                  row[len("data: "):]
                )
                if "usage" in value:
                  data = value; break
          except:
            ...

    await self.db_transaction(
      db, key, data, request
    )
  
  async def db_transaction(self, db: db, key: Keys, data: Dict, request: Request):
    if key.user.is_admin:
      return

    id = glom(
      data, "id"
    )

    path = str(
      request.url.path
    )
    
    amount = glom(
      data, 
      "usage.cost",
      default = int(0)
    )

    model = glom(
      await request.json(),
      "model", default=None
    )

    ##################
    type = "text"
    if "embedding" in model:
      type = "embeddings"

    amount \
    = amount * \
    env.dollar * \
    env.exchange[type]
    ##################

    record = Transactions(
      type = "debit",
      amount = amount,

      user_id = (
        key.user_id
      ),

      details = dict(
        id = str(id),
        path = str(path),
        model = str(model),
        token = str(key.token),
      )
    )

    record = db.add(record)
    await db.commit()

##################