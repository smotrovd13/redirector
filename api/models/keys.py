from models.base import *
from models.users import Users

class Keys(BaseSQL):
  __tablename__ = "keys"
  ##################
  name: Mapped[str] = mapped_column(
    String(250)
  )
  token: Mapped[str] = mapped_column(
    String(50), 
    unique=True,
    server_default=text(
      "encode(gen_random_bytes(16), 'hex')"
    )
  )
  user: Mapped[Users] = relationship(
    Users, lazy="selectin"
  )
  user_id: Mapped[UUID] = mapped_column_fk(
    'users.id', index=True
  )

class KeysJSON(BaseJSON):
  name: string
  token: string = None