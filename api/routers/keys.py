from models import *
from routers import *

from config import db
from config import user

from models.keys import Keys
from models.keys import KeysJSON

api_keys = APIRouter(
  prefix="/api/keys"
)

##################

@api_keys.get("")
async def route_api(db: db, user: user) -> Page[KeysJSON]:
  query = select(
    Keys
  ).where(
    Keys.user_id == user.id
  ).order_by(
    Keys.created_at.desc()
  )
  return await paginate(db, query)

@api_keys.put("")
async def route_api(db: db, user: user, body: KeysJSON) -> KeysJSON:
  record = Keys(
    id = body.id,
    name = body.name,
    user_id = user.id,
  )
  return await record.record(db)

@api_keys.post("")
async def route_api(db: db, user: user, body: KeysJSON) -> KeysJSON:
  record = Keys(
    id = None,
    name = body.name,
    user_id = user.id,
  )
  return await record.record(db)

##################

@api_keys.get("/{id}")
async def route_api(db: db, user: user, id: uuid) -> KeysJSON:
  record = (
    await db.execute(
      select(
        Keys
      ).where(
        Keys.id == id,
        Keys.user_id == user.id
      )
    )
  ).scalar_one_or_none()

  if not record:
    raise HTTPException(
      status_code=404
    )
  
  return record

@api_keys.delete("/{id}")
async def route_api(db: db, user: user, id: uuid) -> KeysJSON | bool:
  record = (
    await db.execute(
      select(
        Keys
      ).where(
        Keys.id == id,
        Keys.user_id == user.id
      )
    )
  ).scalar_one_or_none()

  if not record:
    raise HTTPException(
      status_code=404
    )
  
  await record.delete(db)
  return True