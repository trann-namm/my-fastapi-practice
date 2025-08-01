from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.utils.db_utils import SessionLocal
from src.models.library_models import Book

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/books")
def list_books(db: Session = Depends(get_db)):
    return db.query(Book).all()


@router.get("/books/{book_id}")
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).get(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@router.post("/books")
def add_book(book: dict, db: Session = Depends(get_db)):
    new_book = Book(**book, available_quantity=book["total_quantity"])
    db.add(new_book)
    db.commit()
    db.refresh(new_book)
    return new_book
