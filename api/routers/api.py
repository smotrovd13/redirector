from routers import *

api = APIRouter(
  prefix="/api"
)

@api.get("")
def route_api() -> dict:
  return {"status": True}