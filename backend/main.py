from fastapi import FastAPI, Depends
from sqlmodel import SQLModel, Field, Session, select
from typing import Optional, List
from backend.database import create_db_and_tables, get_session
from datetime import datetime
from pydantic import BaseModel

app = FastAPI()

# Models
class Book(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    author: str

class Review(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    book_id: int = Field(foreign_key="book.id")
    user_name: str
    rating: int
    comment: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

# Pydantic model for review input
class ReviewCreate(BaseModel):
    user_name: str
    rating: int
    comment: str

# On Startup
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Book Endpoints
@app.post("/books/", response_model=Book)
def add_book(book: Book, session: Session = Depends(get_session)):
    session.add(book)
    session.commit()
    session.refresh(book)
    return book

@app.get("/books/", response_model=List[Book])
def list_books(session: Session = Depends(get_session)):
    statement = select(Book)
    results = session.exec(statement).all()
    return results

@app.delete("/books/title/{book_title}", response_model=dict)
def delete_book_by_title(book_title: str, session: Session = Depends(get_session)):
    statement = select(Book).where(Book.title == book_title)
    book = session.exec(statement).first()
    if book:
        session.delete(book)
        session.commit()
        return {"message": f"Book '{book.title}' deleted successfully"}
    else:
        return {"message": "Book does not exist"}

# Review Endpoints
@app.post("/books/{book_id}/reviews")
def add_review(book_id: int, review: ReviewCreate, session: Session = Depends(get_session)):
    # Check if book exists
    book = session.get(Book, book_id)
    if not book:
        return {"message": "Book not found"}

    new_review = Review(
        book_id=book_id,
        user_name=review.user_name,
        rating=review.rating,
        comment=review.comment
    )
    session.add(new_review)
    session.commit()
    session.refresh(new_review)
    return {"message": "Review added successfully", "review": new_review}

@app.get("/books/{book_id}/reviews", response_model=List[Review])
def list_reviews(book_id: int, session: Session = Depends(get_session)):
    statement = select(Review).where(Review.book_id == book_id)
    reviews = session.exec(statement).all()
    return reviews

# Root
@app.get("/")
def root():
    return {"message": "Backend is running ✅"}
