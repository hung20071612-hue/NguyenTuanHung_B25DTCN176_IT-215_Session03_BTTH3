from fastapi import FastAPI

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Lê Minh Thu",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "Web API Design",
        "author": "Phạm Lan Hồng",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "Database System",
        "author": "Lê Minh Huyền",
        "category": "database",
        "year": 2020,
        "is_available": True
    }
]

app = FastAPI()

@app.get("/books/statistics")
def get_statistics():
    available_books = 0
    borrowed_books = 0
    for i in books:
        if i["is_available"] == True:
            available_books += 1
        if i["is_available"] == False:
            borrowed_books += 1
    total_books = len(books)
    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }

@app.get("/books/categories")
def get_categories():
    book_list = []
    for i in books:
        if i["category"] not in book_list:
            book_list.append(i["category"])
    return {
         "categories": book_list
    }

@app.get("/books/latest")
def get_latest():
    max_year = max(books, key=lambda i: i["year"])
    return max_year