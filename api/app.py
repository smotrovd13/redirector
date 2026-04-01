from fastapi import FastAPI
from fastapi_pagination import add_pagination
from fastapi.middleware.cors import CORSMiddleware

from config import env
from lifespan import lifespan
from exception import exception

from routers.api import api
from routers.auth import api_auth
from routers.keys import api_keys
from routers.models import api_models
from routers.payments import api_payments
from routers.schedules import api_schedules
from routers.transactions import api_transactions

from fastapi.exceptions import HTTPException
from fastapi.exceptions import RequestValidationError

app = FastAPI(
  docs_url=None,
  redoc_url=None,
  openapi_url=None,
  lifespan=lifespan,
  exception_handlers={
    HTTPException: exception
  }
)
add_pagination(app)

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

@app.exception_handler(RequestValidationError)
async def exception_handler(_, exc: Exception):
  return exception(_, HTTPException(status_code=422))

app.include_router(api)
app.include_router(api_auth)
app.include_router(api_keys)
app.include_router(api_models)
app.include_router(api_payments)
app.include_router(api_schedules)
app.include_router(api_transactions)
    
if __name__ == "__main__":
  from uvicorn import run

  config = dict(
    host=env.host,
    port=env.port,
  )

  run("app:app", **config, reload=1)