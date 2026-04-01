from models import *

from config import db
from config import Base
from typing import Annotated

class BaseSQL(Base):
  __abstract__ = True

  id: Mapped[UUID] = mapped_column(
    UUID,
    primary_key=True,
    server_default=text("uuid_generate_v4()")
  )

  created_at: Mapped[datetime] = mapped_column(
    DateTime,
    index=True,
    server_default=text("(NOW() AT TIME ZONE 'UTC')")
  )

  updated_at: Mapped[datetime] = mapped_column(
    DateTime,
    index=True,
    onupdate=text("(NOW() AT TIME ZONE 'UTC')"),
    server_default=text("(NOW() AT TIME ZONE 'UTC')")
  )

  async def delete(self, db: db):
    await db.delete(self)
    await db.commit()
  
  async def record(self, db: db):
    record = await db.merge(self)
    result = await db.commit()
    await db.refresh(record)
    return record

##################

class BaseJSON(BaseModel):
  id: uuid | None = None
  created_at: datetime | None = None
  updated_at: datetime | None = None

  def timestamp(value):
    timestamp = value.timestamp()
    return int((timestamp) * 1000)

  model_config = ConfigDict(
    json_encoders = {
      datetime: timestamp
    },
    from_attributes = True
  )

##################

def mapped_column_fk(target: str, **kwargs):
  column = ForeignKey(
    target, 
    onupdate='CASCADE', 
    ondelete='CASCADE',
  )
  return mapped_column(column, **kwargs)

##################

class BeforeValidators:
  def string(value):
    if isinstance(value, str):
      return str.strip(value)
    return value

##################

email = Annotated[
  EmailStr,
  Field(
    min_length=1
  ),
  BeforeValidator(
    BeforeValidators.string
  )
]

string = Annotated[
  str,
  Field(
    min_length=1
  ),
  BeforeValidator(
    BeforeValidators.string
  )
]