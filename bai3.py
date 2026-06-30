from fastapi import FastAPI

app = FastAPI()

books = [
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2020,
        "is_available": True
    },
    {
        "id": 2,
        "title": "HTML & CSS",
        "author": "Tran Thi B",
        "category": "web",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 3,
        "title": "SQL Database",
        "author": "Le Van C",
        "category": "database",
        "year": 2019,
        "is_available": True
    },
    {
        "id": 4,
        "title": "Computer Network",
        "author": "Pham Van D",
        "category": "network",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 5,
        "title": "Advanced Python",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2021,
        "is_available": False
    },
    {
        "id": 6,
        "title": "FastAPI Basic",
        "author": "Nguyen Van A",
        "category": "web",
        "year": 2023,
        "is_available": True
    }
]


@app.get("/books/statistics")
def statistics():
    total_books = len(books)
    available_books = sum(book["is_available"] for book in books)
    borrowed_books = total_books - available_books

    return {
        "total_books": total_books,
        "available_books": available_books,
        "borrowed_books": borrowed_books
    }

@app.get("/books/categories")
def categories():
    return {
        "categories": list(set(book["category"] for book in books))
    }

@app.get("/books/latest")
def latest_book():
    if not books:
        return {"message": "No books available"}
    return max(books, key=lambda book: book["year"])