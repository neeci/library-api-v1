# Library Management Backend V1 (FastAPI)
This is a backend REST API for a simple Library Management System, built with FastAPI, SQLAlchemy, and PostgreSQL.
It supports managing authors, books, borrowers, and book borrowing records.

This project was built as part of my backend learning journey to practice:
- CRUD operation
- Database relationships
- ORM usage
- API design with FastAPI

# Features
Authors
- Create, read, update, delete authors

Books
- Create, read, update, delete books
- Track available copies

Borrowers
- Register borrowers
- View borrower list

Borrowing System
- Borrow books: track borrowed and returned books
- PostgreSQL database
- SQLAlchemy ORM
- Pydantic validation
- Clean REST-style endpoints

# Database Design
The project uses 4 tables:
- authors
- books
- borrowers
- borrowedbooks

# Tech Stack
- FastAPI
- SQLAlchemy
- PostgreSQL
- Pydantic
- Uvicorn

# API Endpoints
Authors
- POST /authors
- GET /authors
- GET /authors/{id}
- PUT /authors/{id}
- DELETE /authors/{id}

Books
- POST /books
- GET /books
- GET /books/{id}
- PUT /books/{id}
- DELETE /books/{id}

Borrowers
- POST /borrower
- GET /borrowers
- GET /borrower/{id}

Borrowing
- POST /borrower/{borrower_id}/{book_id} 
- GET /borrowed 

## Author
- Built by Nissi (Backend Developer)