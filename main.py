
from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

books=[]

class Book (BaseModel) :
     title: str
     author: str
     year: int
     
@app.get("/books")
def get_books():
    return books


@app.post("/books")
def add_book(book:Book):
    books.append(book)
    return {"message": f"kitab elave olundu", "book":f"{book.name}"}

@app.get("/books/{id}")
def show_book(id: int):
    if id >=len(books):
        return   {"message": "kitab yoxdu bele"}
    
    return books[id]

@app.put("/books/{id}")
def change_book(id: int,book:Book):
    if id>=len(books):
        return "kitab yoxdu"
    books[id]=book
    
    return {"message": f"kitab elave olundu", "book": {book.name} }

@app.delete("/books/{id}")
def delete_book(id: int,book:Book):
    if id >=len(books):
        return "kitab yoxdu"
    
    deleting_book=books.pop(book)
    
    return {"message": f"kitab silindi", "deleted book": deleting_book}

#         raise HTTPException(status_code=404, detail="Kitab tapılmadı")
