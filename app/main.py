# app/main.py
from fastapi import FastAPI
from contextlib import asynccontextmanager
from .database import create_database_table
from .routers.book_router import router
from .models.books import Book
from .models.events import Event
from .routers.event_router import event_router
@asynccontextmanager
async def lifespan(app:FastAPI):
    print("アプリの起動をします")
    create_database_table()
    yield
    print("アプリの終了をします")

app = FastAPI(lifespan=lifespan)
app.include_router(router=router)
app.include_router(router=event_router)
@app.get("/")
def get_hello():
    print("hello docker")
    return {"message": "hello"}