
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.sync_service import sync_books

from app.database import SessionLocal
from app.models import Book
from app.schemas import BookResponse

router = APIRouter(prefix="/books", tags=["Books"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=list[BookResponse])
def get_books(db: Session = Depends(get_db)):
    return db.query(Book).all()

@router.post("/sync")
def synchronize_books(search_query: str = "python programming"):
    try:
        result = sync_books(search_query)
        return result

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Book synchronization failed"
        )    


@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    book = db.query(Book).filter(Book.id == book_id).first()

    if not book:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    return book
