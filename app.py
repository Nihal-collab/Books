from fastapi import FastAPI, Request,HTTPException
from pydantic import BaseModel
from typing import Optional
app=FastAPI()

class Book(BaseModel):
    id:int
    author_name:str
    book_name:str
    price:int


class BookUpdate(BaseModel):  # For partial updates
    author_name: Optional[str] = None
    book_name: Optional[str] = None
    price: Optional[int] = None

Books=[  Book(id=1, author_name="Nihal", book_name="My life I Die", price=450),
    Book(id=2, author_name="Vishnu", book_name="My life My Rules", price=350),
    Book(id=3, author_name="Sahiti", book_name="My life I Rule", price=250),
    Book(id=4, author_name="Sai", book_name="My life", price=550),
    Book(id=5, author_name="Sankar", book_name="Death Sentence", price=220),
    Book(id=6, author_name="Vaibhav", book_name="My life My Wish", price=320)
]


@app.get('/get_books')
async def getBooks():
    return Books


@app.get('/get_book/{id}')
async def getBook(id: int):
    print(id)
    return list(filter(lambda x:x['id']==id,Books))


@app.get('/get_book_data')
async def getBookData(author_name:str='',book_name:str=''):
    return list(filter(lambda x:author_name.casefold() in x['author_name'].casefold() and book_name.casefold() in x['book_name'].casefold(),Books))

@app.post('/post_book')
async def postBook(book:Book):
    Books.append(book)            
    return {"message": "Book added successfully", "book": book}


@app.put('/put_book/{id}')
async def putBook(id: int, updated_book: BookUpdate):
    for idx, book in enumerate(Books):
        if book.id == id:
            update_data = updated_book.dict(exclude_unset=True)
            updated = book.copy(update=update_data)   # create new book with updates
            Books[idx] = updated
            return {"message": "Book updated successfully", "book": updated}
    raise HTTPException(status_code=404, detail="Book not found")


@app.delete('/delete_book/{id}')
async def deleteBook(id:int):
     for book in Books:
        if book.id == id:
            Books.remove(book)
            return {"message": "Book deleted successfully", "book": book}
     raise HTTPException(status_code=404, detail="Book not found")