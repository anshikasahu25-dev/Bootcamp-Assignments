
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Library API")

# 3 books
books = [
    {
        "id": 1,
        "title": "Python Basics",
        "author": "John",
        "available": True
    },
    {
        "id": 2,
        "title": "Learn SQL",
        "author": "David",
        "available": False
    },
    {
        "id": 3,
        "title": "FastAPI Guide",
        "author": "Alex",
        "available": True
    }
]

# Book model
class BookCreate(BaseModel):
    title: str
    author: str
    available: bool = True


# GET all books with optional filter
@app.get("/books")
def get_books(available: bool = None):
    if available is None:
        return books

    return [
        book for book in books
        if book["available"] == available
    ]


# GET book statistics
@app.get("/books/stats")
def book_stats():
    total = len(books)
    available_count = sum(
        1 for book in books if book["available"]
    )

    return {
        "total": total,
        "available": available_count
    }


# GET book by ID
@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )


# POST create a new book
@app.post("/books", status_code=201)
def create_book(book: BookCreate):
    for existing_book in books:
        if existing_book["title"].lower() == book.title.lower():
            raise HTTPException(
                status_code=400,
                detail="Book already exists"
            )

    new_book = {
        "id": max(b["id"] for b in books) + 1,
        "title": book.title,
        "author": book.author,
        "available": book.available
    }

    books.append(new_book)
    return new_book
