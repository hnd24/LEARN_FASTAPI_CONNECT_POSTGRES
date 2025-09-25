from sqlalchemy.orm import Session
from .models import Book
from .schemas import BookCreate, BookResponse


def create_book(db: Session, book: BookCreate) -> BookResponse:
    db_book = Book(**book.model_dump())
    db.add(db_book)
    db.commit()
    db.refresh(db_book)
    return db_book

def get_books(db: Session, skip: int = 0, limit: int = 100) -> list[BookResponse]:
    return db.query(Book).offset(skip).limit(limit).all()


def get_book(db: Session, book_id: int) -> BookResponse | None:
    return db.query(Book).filter(Book.id == book_id).first()

def delete_book(db: Session, book_id: int) -> bool:
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if db_book:
        db.delete(db_book)
        db.commit()
        return True
    return False

def update_book(db: Session, book_id: int, book: BookCreate) -> BookResponse | None:
    db_book = db.query(Book).filter(Book.id == book_id).first()
    if db_book:
        for key, value in book.model_dump().items():
            setattr(db_book, key, value)
        db.commit()
        db.refresh(db_book)
        return db_book
    return None