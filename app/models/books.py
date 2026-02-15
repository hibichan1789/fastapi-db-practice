# app/models/books.py
from sqlmodel import SQLModel, Field
from typing import Optional

class BookBase(SQLModel):
    title:str=Field(..., max_length=100)
    author:str=Field(..., max_length=100)
    price:int=Field(..., ge=0)
    is_bestseller:bool=Field(default=False)

class Book(BookBase, table=True):
    id:Optional[int] = Field(default=None, primary_key=True)

class BookRequest(BookBase):
    pass

class BookResponse(BookBase):
    id:int

class BookPatch(SQLModel):
    title:Optional[str]=Field(default=None, max_length=100)
    author:Optional[str]=Field(default=None, max_length=100)
    price:Optional[int]=Field(default=None, ge=0)
    is_bestseller:Optional[bool]=Field(default=None)