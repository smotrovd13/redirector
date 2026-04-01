from models import *
from routers import *

from config import db
from models.keys import Keys

from services.ai import AIServices
from services.auth import AuthService

api_ai = APIRouter()

@api_ai.post("/v1/embeddings")
@api_ai.post("/v1/chat/completions")
async def route_api(db: db, request: Request):
  ai = AIServices()

  ##################
  token = request \
  .headers.get("authorization", "")

  if token.lower().startswith("bearer "):
    token = token.split(" ")[1]
  ##################

  key: Keys = await \
  AuthService.get_key(
    db, token
  )

  is_stream = await ai \
  .get_is_stream(request)

  if is_stream == False:
    return await \
    ai.get_response(
      db, key, request
    )
  elif is_stream == True:
    return StreamingResponse(
      content = ai.get_streaming(
        db, key, request
      ),
      media_type = "text/event-stream"
    )