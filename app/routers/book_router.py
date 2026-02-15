# app/routers/book_router.py
from fastapi import APIRouter, Depends, Query, Path, HTTPException
from typing import Optional
from ..models.books import BookRequest, BookResponse, Book, BookPatch
from ..database import get_session
from sqlmodel import Session, select, col
router = APIRouter(prefix="/books", tags=["books"])

@router.post("", response_model=BookResponse)
def register_book(book:BookRequest, session:Session=Depends(get_session)):
    db_book = Book.model_validate(book)
    session.add(db_book)
    session.commit()
    session.refresh(db_book)
    return db_book


#あえてクエリだけを取り出して、条件分岐した方が拡張性が高い気がする
@router.get("", response_model=list[BookResponse])
def get_books(author:Optional[str]=Query(default=None), session:Session=Depends(get_session)):
    query = select(Book)
    if author is not None:
        query = query.where(col(Book.author).contains(author))
    db_books = session.exec(query).all()
    return db_books

@router.get("/{book_id}", response_model=BookResponse)
def get_book_by_id(book_id:int=Path(..., ge=1), session:Session=Depends(get_session)):
    target_book = session.get(Book, book_id)
    if not target_book:
        raise HTTPException(status_code=404, detail="book not found")
    return target_book

@router.patch("/{book_id}", response_model=BookResponse)
def patch_book_by_id(
                    book_patch:BookPatch,
                    book_id:int=Path(..., ge=1),
                    session:Session=Depends(get_session)
                    ):
    target_book = session.get(Book, book_id)
    if not target_book:
        raise HTTPException(status_code=404, detail="book not found")
    update_dict = book_patch.model_dump(exclude_unset=True)
    print(update_dict)
    target_book.sqlmodel_update(update_dict)
    session.add(target_book)
    session.commit()
    session.refresh(target_book)
    return target_book

@router.delete("/{book_id}", status_code=204)
def delete_book_by_id(book_id:int=Path(...,ge=1), session:Session=Depends(get_session)):
    target_book = session.get(Book, book_id)
    if not target_book:
        raise HTTPException(status_code=404, detail="book not found")
    session.delete(target_book)
    session.commit()
    return