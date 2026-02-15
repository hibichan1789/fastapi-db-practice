# app/main.py
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def get_hello():
    print("hello docker")
    return {"message": "hello"}