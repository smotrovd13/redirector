from config import close_db
from config import create_db

async def lifespan(app):
  await create_db()
  
  yield

  await close_db()