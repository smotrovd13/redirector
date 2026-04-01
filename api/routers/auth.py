from models import *
from routers import *

from config import db
from config import user

from models.auth import *
from models.users import *
from models.transactions import *

from services.auth import AuthService
from services.email import EmailService

api_auth = APIRouter(
  prefix="/api/auth"
)

##################

@api_auth.get("")
async def route_api(user: user) -> UsersJSON:
  return user

@api_auth.post("/signin")
async def route_api(db: db, body: SignIn) -> UsersJSON:
  return await AuthService \
  .user_signin(db, body.email, body.password)
  
@api_auth.post("/reset")
async def route_api(db: db, body: Reset) -> UsersJSON:
  user: Users = await \
  AuthService.user_reset(
    db, body.email
  )

  await EmailService.auth(
    user.email, user.password
  )

  user.token = None; return user

@api_auth.post("/signup")
async def route_api(db: db, body: SignUp) -> UsersJSON:
  user: Users = await \
  AuthService.user_signup(
    db, body.email
  )

  try:
    await EmailService.auth(
      user.email, user.password
    )
  except:
    user = await user.delete(db)

  if not user:
    raise HTTPException(
      status_code=500
    )

  ##################
  record = Transactions(
    type = "credit",
    amount = 10.0000,
    user_id = user.id
  )
  await record.record(db)
  ##################

  user.token = None; return user