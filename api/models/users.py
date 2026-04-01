from config import db
from models.base import *
from models.transactions import Transactions

class Users(BaseSQL):
  __tablename__ = "users"
  ##################
  email: Mapped[str] = mapped_column(
    String(250), index=True, unique=True
  )
  password: Mapped[str] = mapped_column(
    String(250), index=True, unique=False
  )
  is_admin: Mapped[bool] = mapped_column(
    Boolean(), server_default=text("false")
  )
  is_active: Mapped[bool] = mapped_column(
    Boolean(), server_default=text("true")
  )
  ##################
  token: Mapped[str] = mapped_column(
    String(250), Computed(
      text(
        """
        encode(
          digest(
            email::text
            || password::text
            || is_admin::text
            || is_active::text, 'sha256'
          ), 'hex'
        )
        """
      ), persisted=True
    ), index=True
  )
  ##################
  async def get_balance(self, db: db) -> float:
    return (
      await db.scalar(
        select(func.coalesce(
          cast(
            func.sum(case(
              (Transactions.type == "debit", -Transactions.amount),
              (Transactions.type == "credit", Transactions.amount),
            )), Float
          ),
        0)).where(
          Transactions.user_id == self.id
        )
      )
    )
  
class UsersJSON(BaseJSON):
  email: string = None
  token: string | None = None