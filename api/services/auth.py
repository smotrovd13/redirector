from models import *
from routers import *

from config import db
from models.keys import Keys
from models.users import Users

class AuthService:

  async def keygen() -> str:
    import string, secrets
    symbol = string.ascii_letters + string.digits
    return ''.join(secrets.choice(symbol) for _ in range(15))

  async def get_key(db: db, token: str) -> Keys:
    if not token:
      raise HTTPException(
        status_code=403
      )

    record = (
      await db.execute(
        select(Keys).where(
          Keys.token == token
        )
      )
    ).scalar_one_or_none()

    if not record:
      raise HTTPException(
        status_code=403
      )
    elif not record.user:
      raise HTTPException(
        status_code=403
      )
    elif not record.user.is_active:
      raise HTTPException(
        status_code=403
      )

    balance: float = await \
    record.user.get_balance(db)

    if balance <= 0:
      raise HTTPException(
        status_code=402
      )
    
    return record
  
  async def get_user(db: db, token: str) -> Users:
    record = (
      await db.execute(
        select(Users).where(
          Users.token == token
        )
      )
    ).scalar_one_or_none()

    if not record:
      raise HTTPException(
        status_code=403
      )
    elif not record.is_active:
      raise HTTPException(
        status_code=403
      )
    return record
  
  async def user_reset(db: db, email: str) -> Users:
    record = (
      await db.execute(
        select(Users).where(
          Users.email == email
        )
      )
    ).scalar_one_or_none()

    if not record:
      raise HTTPException(
        status_code=404, detail=\
        "Пользователь не существует"
      )
    
    record.password = \
    await AuthService.keygen()

    return await record.record(db)

  async def user_signup(db: db, email: str) -> Users:
    record = (
      await db.execute(
        select(Users).where(
          Users.email == email
        )
      )
    ).scalar_one_or_none()

    if record:
      raise HTTPException(
        status_code=409, detail=\
        "Пользователь уже существует"
      )
    
    record = Users(
      email = email,
      password = await \
      AuthService.keygen()
    )

    return await record.record(db)

  async def user_signin(db: db, email: str, password: str) -> Users:
    record = (
      await db.execute(
        select(Users).where(
          Users.email == email,
          Users.password == password
        )
      )
    ).scalar_one_or_none()

    if not record:
      raise HTTPException(
        status_code=403
      )
    elif not record.is_active:
      raise HTTPException(
        status_code=403
      )
    
    return record