from models import *
from routers import *

from config import db
from config import env

from models.models import Models
from models.models import ModelsJSON

api_models = APIRouter(
  prefix="/api/models"
)

@api_models.get("")
async def route_api(db: db) -> Page[ModelsJSON]:
  query = select(
    Models
  ).order_by(
    func.array_position(
      env.models_ai, Models.id
    )
  )
  
  return await paginate(db, query)