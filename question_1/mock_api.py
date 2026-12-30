from fastapi import FastAPI

app = FastAPI()

books=[
    {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "year": None},
    {"title": "To Kill a Mockingbird", "author": "Harper Lee", "year": 1960},
    {"title": "1984", "author": "George Orwell", "year": 1949},
    {"title": "Wings of Fire", "author": "A.P.J. Abdul Kalam", "year": 1999},
    {"title": "The Alchemist", "author": "Paulo Coelho", "year": 1988},
    {"title": "1984", "author": "George Orwell", "year": 1948},

]

@app.get("/books")
async def get_books():
    return {"books": books}