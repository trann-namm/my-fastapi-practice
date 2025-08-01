from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import date
from src.utils.db_utils import SessionLocal
from src.models.library_models import Rental, Book

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/rent")
def rent_book(user_id: int, book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).get(book_id)
    if not book or book.available_quantity <= 0:
        raise HTTPException(status_code=400, detail="Book not available")

    rental = Rental(
        user_id=user_id, book_id=book_id, rent_date=date.today(), is_returned=False
    )
    db.add(rental)
    book.available_quantity -= 1
    db.commit()
    return {"message": "Book rented successfully", "rental_id": rental.id}


@router.post("/return")
def return_book(rental_id: int, db: Session = Depends(get_db)):
    rental = db.query(Rental).get(rental_id)
    if not rental or rental.is_returned:
        raise HTTPException(
            status_code=400, detail="Invalid or already returned rental"
        )

    rental.return_date = date.today()
    rental.is_returned = True

    # Update book availability
    book = db.query(Book).get(rental.book_id)
    book.available_quantity += 1

    db.commit()
    return {"message": "Book returned successfully"}
