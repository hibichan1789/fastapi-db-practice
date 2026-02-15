# app/main.py
from fastapi import FastAPI
from contextlib import asynccontextmanager
from .database import create_database_table
from .models import TaskBase
from .tasks import router
@asynccontextmanager
async def lifespan(app:FastAPI):
    print("アプリの起動をします")
    create_database_table()
    yield
    print("アプリの終了をします")

app = FastAPI(lifespan=lifespan)
app.include_router(router=router)
@app.get("/")
def get_hello():
    print("hello docker")
    return {"message": "hello"}