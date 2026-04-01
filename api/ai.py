from config import env

from fastapi import FastAPI
from lifespan import lifespan
from exception import exception

from routers.api import api
from routers.ai import api_ai

from fastapi.exceptions import HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
  docs_url=None,
  redoc_url=None,
  openapi_url=None,
  lifespan=lifespan,
  exception_handlers={
    HTTPException: exception
  }
)

app.add_middleware(
  CORSMiddleware,
  allow_origins=["*"],
  allow_methods=["*"],
  allow_headers=["*"],
  allow_credentials=True,
)

@app.exception_handler(Exception)
async def exception_handler(_, exc: Exception):
  return exception(_, HTTPException(status_code=500))

app.include_router(api)
app.include_router(api_ai)

if __name__ == "__main__":
  from uvicorn import run

  config = dict(
    host=env.host,
    port=env.port + 1,
  )

  run("ai:app", **config, reload=1)