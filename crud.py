from fastapi import FastAPI, HTTPException,status
from pydantic import BaseModel


books=[
    {
    "id": 1,
    "author": "George Orwell",
    "title": "1984",
    "year": 1949
  },
  {
    "id": 2,
    "author": "Herman Melville",
    "title": "Moby-Dick",
    "year": 1851
  },
  {
    "id": 3,
    "author": "J.K. Rowling",
    "title": "Harry Potter and the Sorcerer's Stone",
    "year": 1997
  },
  {
    "id": 4,
    "author": "F. Scott Fitzgerald",
    "title": "The Great Gatsby",
    "year": 1925
  },
  {
    "id": 5,
    "author": "Tolkien, J.R.R.",
    "title": "The Hobbit",
    "year": 1937
  }
]


app = FastAPI()

@app.get("/books")
def get_book():
    return books


@app.get("/books/{book_id}")
def get_book_by_id(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")


class Book(BaseModel):
    id: int     
    author: str
    title: str
    year: int

@app.post("/book")
def create_book(book: Book):
    new_book=book.model_dump()
    books.append(new_book)
    return new_book



class BookUpdate(BaseModel):   
    author: str
    title: str
    year: int

@app.put("/book/{book_id}")
def update_book(book_id: int, book_Update: BookUpdate):
    for book in books:
        if book["id"] == book_id:
            book["author"] = book_Update.author
            book["title"] = book_Update.title
            book["year"] = book_Update.year
            return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")



@app.delete("/book/{book_id}")
def delete_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            return {"message": "Book deleted successfully"}
    raise HTTPException(status_code=status  .HTTP_404_NOT_FOUND, detail="Book not found")