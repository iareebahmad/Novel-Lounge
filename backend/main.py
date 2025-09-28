from fastapi import FastAPI, Depends
from sqlmodel import SQLModel, Field, Session, select
from typing import Optional, List
from backend.database import create_db_and_tables, get_session

app = FastAPI()

# Model
class Book(SQLModel, table= True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    author: str

# Create Table on startup
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# API Endpoints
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


@app.get("/")
def root():
    return {"message": "Backend is running ✅"}