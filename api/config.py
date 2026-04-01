from typing import Annotated
from pydantic_settings import BaseSettings
from pydantic_settings import SettingsConfigDict

from fastapi import Depends
from fastapi.requests import Request
from fastapi.exceptions import HTTPException

from sqlalchemy.orm import DeclarativeBase
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.ext.asyncio import async_sessionmaker
from sqlalchemy.ext.asyncio import create_async_engine

##################

class Server(
  BaseSettings
):
  port: int = 1000
  host: str = "0.0.0.0"
  db_url: str | None = None

class Mail(
  BaseSettings
):
  mail_port: int
  mail_server: str
  mail_password: str
  mail_username: str

class Service(
  BaseSettings
):
  yookassa_id: str
  yookassa_key: str
  openrouter_key: str

class Models(
  BaseSettings
):
  dollar: int = 85

  exchange: dict = {
    "text": 2,
    "embeddings": 2
  }

  models_ai: list = [
    # OpenAI
    "openai/gpt-5",
    "openai/gpt-5-mini",
    "openai/gpt-5-nano",
    # Google
    "google/gemini-2.5-pro",
    "google/gemini-2.5-flash",
    "google/gemini-2.5-flash-lite",
    # Anthropic
    "anthropic/claude-opus-4.5",
    "anthropic/claude-sonnet-4.5",
    "anthropic/claude-haiku-4.5",
    # DeepSeek
    "deepseek/deepseek-chat-v3.1",
    # Embedding
    "google/gemini-embedding-001",
    "openai/text-embedding-3-small",
    "openai/text-embedding-3-large",
  ]

class Settings(
  Mail, Server, Service, Models
):
  model_config = \
  SettingsConfigDict(
    extra='ignore',
    env_file=".env",
  )
  
env = Settings()

##################

engine = create_async_engine(
  url=env.db_url
)
session = async_sessionmaker(
  engine,
  class_=AsyncSession,
  expire_on_commit=False
)

class Base(DeclarativeBase):
  ...

async def close_db():
  await engine.dispose()

async def create_db():
  async with engine.begin() as session:
    await session.run_sync(Base.metadata.create_all)

##################

async def get_db():
  async with session() as db:
    yield db

db = Annotated[AsyncSession, Depends(get_db)]

##################

from models.users import Users
from services.auth import AuthService

async def get_user(
  request: Request, db: AsyncSession = Depends(get_db)
) -> Users:
  token = request \
  .headers.get("token")
  
  if not token:
    raise HTTPException(
      status_code=403
    )
  return await AuthService.get_user(db, token)

user = Annotated[Users, Depends(get_user)]

##################