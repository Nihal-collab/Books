from fastapi import FastAPI, Request,HTTPException


app=FastAPI()



Books=[{"id":1,"author_name":"Nihal","book_name":"My life I Die","Price":450},
       {"id":2,"author_name":"Vishnu","book_name":"My life My  Rules","Price":350},
       {"id":3,"author_name":"Sahiti","book_name":"My life I Rule","Price":250},
       {"id":4,"author_name":"Sai","book_name":"My life","Price":550},
       {"id":5,"author_name":"Sankar","book_name":"Death Sentance","Price":220},
       {"id":6,"author_name":"Vaibhav","book_name":"My life My wish","Price":320}]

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
async def postBook(request:Request):
    new_book = await request.json()  
    Books.append(new_book)            
    return {"message": "Book added successfully", "book": new_book}


@app.put('/put_book/{id}')
async def putBook(request:Request,id:int):
     
     updated_data = await request.json() 
     for book in Books:
       
        if book["id"] == id:
            for key, value in updated_data.items():
                if key in book:
                    book[key] = value
            return {"message": "Book partially updated", "book": book}
     raise HTTPException(status_code=404, detail="Book not found")

@app.delete('/delete_book/{id}')
async def deleteBook(id:int):
     for book in Books:
        if book["id"] == id:
            Books.remove(book)
            return {"message": "Book deleted successfully", "book": book}
     raise HTTPException(status_code=404, detail="Book not found")