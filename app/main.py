from fastapi import FastAPI, Depends
from .core.setting import settings
from .database import get_db, engine, disconnect_db, init_db
from typing import Annotated
from sqlalchemy.orm import Session
from app import services, models, schemas
from contextlib import asynccontextmanager
from fastapi import status, Body
from fastapi.responses import JSONResponse

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup code
    init_db()
    yield
    # Shutdown code (if any)
    disconnect_db()


app = FastAPI(title="Book Management API", version="1.0.0", lifespan=lifespan)

print("Database URL:", settings.database_url)

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/books/", response_model=list[schemas.BookResponse], tags=["books"])
async def read_books(db: Annotated[Session, Depends(get_db)], skip: int = 0, limit: int = 10):
    books = services.get_books(db, skip=skip, limit=limit)
    return books

@app.get("/books/{book_id}", response_model=schemas.BookResponse, tags=["books"])
async def read_book(book_id: int, db: Annotated[Session, Depends(get_db)]):
    book = services.get_book(db, book_id=book_id)
    if book is None:
        return {"error": "Book not found"}
    return book

@app.post("/books/", response_model=schemas.BookResponse, tags=["books"])
async def create_book(book: Annotated[schemas.BookCreate, Body()], db: Annotated[Session, Depends(get_db)]):
    return services.create_book(db, book)

@app.patch("/books/{book_id}", response_model=schemas.BookResponse, tags=["books"])
async def update_book(book_id: int, book: Annotated[schemas.BookCreate, Body()], db: Annotated[Session, Depends(get_db)]):
    updated_book = services.update_book(db, book_id=book_id, book=book)
    if updated_book is None:
        return JSONResponse(
            status_code=status.HTTP_404_NOT_FOUND,
            content={"error": "Book not found", "success": False}
        )
    return updated_book

@app.delete("/books/{book_id}", response_model=dict, tags=["books"])
async def delete_book(book_id: int, db: Annotated[Session, Depends(get_db)]):
        result = services.delete_book(db, book_id=book_id)
        if not result:
            return JSONResponse(
                status_code=status.HTTP_404_NOT_FOUND,
                content={"error": "Book not found", "success": False}
            )
        return JSONResponse(
            status_code=status.HTTP_200_OK,
            content={"message": "Book deleted successfully", "success": True}
        )