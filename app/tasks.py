from fastapi import APIRouter, Depends, HTTPException, Query
from typing import Optional
from sqlmodel import Session, select
from .database import get_session
from .models import TaskBase, Task, TaskUpdate
router = APIRouter(prefix="/tasks", tags=["tasks"])



@router.post("", status_code=201)
def create_task(task:TaskBase, session:Session=Depends(get_session)):
    db_task:Task = Task.model_validate(task)#model_validateで変換が行われる
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    print(db_task)
    return db_task

@router.get("", response_model=list[Task])
def get_all(is_completed:Optional[bool]=Query(default=None), session:Session=Depends(get_session)):
    if is_completed == None:
        db_tasks = session.exec(select(Task)).all()
    else:
        db_tasks = session.exec(select(Task).where(Task.is_completed == is_completed)).all()
    return db_tasks

@router.get("/{task_id}", response_model=Task)
def get_by_id(task_id:int, session:Session=Depends(get_session)):
    target_task = session.exec(select(Task).where(Task.id == task_id)).first()
    if not target_task:
        raise HTTPException(status_code=404, detail="task not found")
    return target_task

@router.put("/{task_id}")
def update_by_id(task_id:int, update_task:TaskUpdate, session:Session=Depends(get_session)):
    target_task = session.get(Task, task_id)
    if not target_task:
        raise HTTPException(status_code=404, detail="task not found")
    patch_update(update_task, target_task)
    session.add(target_task)
    session.commit()
    session.refresh(target_task)
    return target_task

def patch_update(update_task:TaskUpdate, target_task:Task):
    if update_task.title:
        target_task.title = update_task.title
    if update_task.description:
        target_task.description = update_task.description
    if update_task.is_completed:
        target_task.is_completed = update_task.is_completed

@router.delete("/{task_id}", status_code=204)
def delete_by_id(task_id:int, session:Session=Depends(get_session)):
    target_task = session.get(Task, task_id)
    if not target_task:
        raise HTTPException(status_code=404, detail="task not found")
    session.delete(target_task)
    session.commit()
    return