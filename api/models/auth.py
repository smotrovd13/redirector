from models import *
from models.base import *

class Reset(BaseModel):
  email: email

class SignIn(BaseModel):
  email: email
  password: string

class SignUp(BaseModel):
  email: email