from config import db
from config import env
from config import user

from models import *
from models.transactions import Transactions

from uuid import uuid4
from yookassa.payment import Payment
from yookassa.configuration import Configuration
from yookassa.domain.notification import WebhookNotification

class YookassaService:

  Configuration.\
  account_id = env.yookassa_id

  Configuration.\
  secret_key = env.yookassa_key

  async def event(db: db, body: dict):
    event = WebhookNotification(body)
    
    if event.type == "notification" and \
      event.event == "payment.succeeded":
        data = event.object

        record = Transactions(
          type = "credit",
          amount = data.amount.value,
          user_id = data.metadata["user_id"]
        )

        db.add(record); await db.commit()

  async def create(user: user, amount: str) -> dict:
    now = \
    datetime.now(
      zone.utc
    )

    token = \
    now.strftime(
      "%y%m%d%H%M"
    )

    return dict(
      Payment.create({
        "amount": {
          "value": str(amount),
          "currency": str("RUB")
        },
        "receipt": {
          "customer": {
            "email": str(user.email)
          },
          "items": [{
            "amount": {
              "value": str(amount),
              "currency": str("RUB")
            },
            "vat_code": 1,
            "quantity": "1.00",
            "description": str(token),
            "payment_mode": "full_payment",
            "payment_subject": str("service")
          }]
        },
        "metadata": {
          "user_id": str(user.id)
        },
        "capture": True,
        "confirmation": {
          "type": "redirect",
          "return_url": """
            https://redirector.dev
          """
        }
      }, uuid4())
    )