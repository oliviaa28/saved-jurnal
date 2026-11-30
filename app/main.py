from fastapi import FastAPI, Depends

from app.models import User
from app.dependencies import get_current_user
from app.schemas import UserRead
from app.routers import folders

app = FastAPI()

app.include_router(folders.router)

@app.get("/")
def home():
    return {"message" : "it workedd"}

@app.get("/me", response_model = UserRead)
def read_me(user: User = Depends(get_current_user)):
    return user
