from fastapi import FastAPI
from app.database import engine, Base
from app.routes.auth_routes import router


import utils.transport
import utils.session
app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(router)

@app.get("/")
def home():
    return {"message": "Auth API Running 🚀"}