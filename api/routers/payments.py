from routers import *

from config import db
from config import user

from models.payments import Payments
from services.yookassa import YookassaService

api_payments = APIRouter(
  prefix="/api/payments"
)

@api_payments.post("/event")
async def route_api(db: db, http: Request):
  await YookassaService.event(
    db, await http.json()
  )

@api_payments.post("/create")
async def route_api(user: user, body: Payments) -> dict:
  if body.amount < 50:
    raise HTTPException(
      status_code=400, detail=\
      "Минимальная сумма платежа 50.00 ₽"
    )
  else:
    return await YookassaService.create(
      user, body.amount
    )