from models import *
from routers import *

from glom import glom
from requests import get

from config import db
from config import env
from models.models import Models

api_schedules = APIRouter(
  prefix="/api/schedules"
)

@api_schedules.get("/price")
async def route_api(db: db):
  dollar = env.dollar
  models = env.models_ai
  exchange = env.exchange

  text = glom(
    get(
      "https://openrouter.ai/api/v1/models"
    ).json(), "data", default=[]
  )
  embeddings = glom(
    get(
      "https://openrouter.ai/api/v1/embeddings/models"
    ).json(), "data", default=[]
  )

  ##################
  for row in (text + embeddings):
    id = glom(
      row, "id"
    )
    
    if id not in models:
      continue

    input_usd = glom(
      row, ("pricing.prompt", float)
    )
    output_usd = glom(
      row, ("pricing.completion", float)
    )

    type = glom(
      row, "architecture.output_modalities.0"
    )

    input_rub = input_usd * dollar * exchange[type]
    output_rub = output_usd * dollar * exchange[type]

    await Models(
      id = id,
      type = type,
      input_usd = input_usd,
      input_rub = input_rub,
      output_usd = output_usd,
      output_rub = output_rub,
    ).record(db)
  ##################

  await db.execute(
    delete(Models).where(
      Models.id.notin_(models)
    )
  )
  await db.commit()