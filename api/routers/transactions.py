from models import *
from routers import *

from config import db
from config import user

from models.transactions import Transactions

api_transactions = APIRouter(
  prefix="/api/transactions"
)

##################

@api_transactions.get("/balance")
async def route_api(db: db, user: user) -> dict:
  return dict(
    total = await user.get_balance(db)
  )

@api_transactions.get("/usage")
async def route_api(db: db, user: user, key: str = None) -> dict:
  today = datetime \
  .now(zone.utc).date()

  next = today + timedelta(days=1)
  ##################
  range = dict(
    today = (today, next),
    yesterday = (today - timedelta(days=1), today),
    last_3_days = (today - timedelta(days=2), next),
    last_7_days = (today - timedelta(days=6), next),
    last_30_days = (today - timedelta(days=29), next),
    last_90_days = (today - timedelta(days=89), next),
  )
  ##################
  columns = []
  for label, value in range.items():
    columns.append(cast(
      func.coalesce(
        func.sum(
          Transactions.amount
        )
        .filter(
          Transactions.created_at < value[1],
          Transactions.created_at >= value[0],
        ), 0
      ), Float
    ).label(label))
  ##################
  query = select(
    *columns
  ).where(
    Transactions.type == "debit",
    Transactions.user_id == user.id
  )

  if key is not None:
    query = query.where(
      Transactions.details
      .contains({"token": key})
    )
  
  return (
    await db.execute(
      query
    )
  ).mappings().one_or_none()