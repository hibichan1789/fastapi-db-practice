from sqlmodel import SQLModel, Field
from typing import Optional

class TaskBase(SQLModel):
    title:str = Field(..., min_length=1, max_length=100)
    description:Optional[str] = Field(default=None,max_length=200)
    is_completed:bool=Field(default=False)

class Task(TaskBase, table=True):
    id:Optional[int] = Field(default=None, primary_key=True)

class TaskUpdate(SQLModel):
    title:Optional[str] = Field(default=None, min_length=1, max_length=100)
    description:Optional[str] = Field(default=None,max_length=200)
    is_completed:Optional[bool] = Field(default=None)