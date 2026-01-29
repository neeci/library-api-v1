from sqlalchemy import Integer, String, Column, ForeignKey, DateTime, create_engine, func
from sqlalchemy.orm import Session, declarative_base, relationship
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from datetime import datetime

database_url = "postgresql://nissi:nissikwasu@localhost:5432/database"
engine = create_engine(database_url, echo=True)
Base = declarative_base()

class Author(Base):
    __tablename__ = "authors"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True)

    books=relationship("Book", back_populates="author")
    

class Book(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    description = Column(String)
    author_id = Column(Integer, ForeignKey('authors.id'))
    available_copies = Column(Integer)

    author=relationship("Author", back_populates="books")
    borrowed_books = relationship("BorrowedBook", back_populates="books")

class Borrower(Base):
    __tablename__ = "borrowers"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True)
    
    borrowedbooks = relationship("BorrowedBook", back_populates="borrowers")

class BorrowedBook(Base):
    __tablename__ = "borrowedbooks"
    id = Column(Integer, primary_key=True)
    book_id = Column(Integer, ForeignKey('books.id'))
    borrowed_id = Column(Integer, ForeignKey('borrowers.id'))
    borrowed_at = Column(DateTime, server_default=func.now())
    returned_at = Column(DateTime, server_default=func.now(), server_onupdate=func.now())

    books =relationship("Book", back_populates="borrowed_books")
    borrowers = relationship("Borrower", back_populates="borrowedbooks")

Base.metadata.create_all(engine)

#response models
class AuthorOut(BaseModel):
    name: str
    email: EmailStr

class BookOut(BaseModel):
    id: int
    title:str
    available_copies: int

    '''class Config():
        from_attributes = True
'''

class BorrowerOut(BaseModel):
    name: str
    email: EmailStr

class BorrowedBookOut(BaseModel):
    book_id: int
    borrowed_id: int
    borrowed_at: datetime
    returned_at: datetime

#DATABASE Functions
def create_author(name:str, email: EmailStr):
    with Session(engine) as session:
        if email is None:
            author = Author(name=name)
        author = Author(name=name, email=email)
        session.add(author)
        session.commit()
        session.refresh(author)
        return author

def list_authors():
    with Session(engine) as session:
        users = session.query(Author).all()
        if users is None:
            raise HTTPException(status_code=404, detail="No user in database")
        return users

def author_by_id(id:int):
    with Session(engine) as session:
        user = session.query(Author).filter(Author.id == id).first()
        if user is not None:
            return user
        else:
            raise HTTPException(status_code=404, detail="User not Found")

def update_author(id:int, name:str=None, email:str=None):
    with Session(engine) as session:
        author = session.query(Author).filter(Author.id == id).first()
        if author is None:
            raise HTTPException(status_code=404, detail="User not Found")
        if name is not None:
            author.name = name
        if email is not None:
            author.email = email
        session.add(author)
        session.commit()
        return {
            "message": f"Author table updated user with id {id} successfully"
        }

def delete_author(author_id:int):
    with Session(engine) as session:
        author = session.query(Author).filter(Author.id == author_id).first()
        if author is None:
            raise HTTPException(status_code=404, detail="User not Found")
        session.delete(author)
        session.commit()
        return {
            "message": f"Author with id: {author_id} has been deleted"
        }

def add_book(title:str, desc: str=None, avail:int=1):
    with Session(engine) as session:
        if desc is None:
            book = Book(title=title, available_copies=avail)
        book = Book(title=title, description=desc, available_copies=avail)
        session.add(book)
        session.commit()
        session.refresh(book)
        return book

def get_books():
    with Session(engine) as session:
        books = session.query(Book).all()
        return books

def get_book_by_id(id:int):
    with Session(engine) as session:
        book = session.query(Book).filter(Book.id == id).first()
        if book is None:
            raise HTTPException(status_code=404, detail="Book not Found")
        return book

def update_book(id:int, title:str=None, author_id:int=None, description:str=None, available_copies:int=None):
    with Session(engine) as session:
        book = session.query(Book).filter(Book.id == id).first()
        if book is None:
            raise HTTPException(status_code=404, detail="Book not Found")
        if title is not None:
            book.title = title
        if author_id is not None:
            book.author_id = author_id
        if description is not None:
            book.description = description
        if available_copies is not None:
            book.available_copies = available_copies
        session.add(book)
        session.commit()
        session.refresh(book)
        return book

def delete_book(id:int):
    with Session(engine) as session:
        book = session.query(Book).filter(Book.id == id).first()
        if book is None:
            raise HTTPException(status_code=404, detail="User not Found")

        session.delete(book)
        session.commit()
        return {
            "Message": f"Book with id:{id} successfully deleted"
        }

def create_borrower(name:str, email:EmailStr=None):
    with Session(engine) as session:
        borrower = Borrower(name=name, email=email)
        session.add(borrower)
        session.commit()
        session.refresh(borrower)
        return borrower

def borrowers_list():
    with Session(engine) as session:
        borrowers = session.query(Borrower).all()
        return borrowers

def get_borrower_by_id(id:int):
    with Session(engine) as session:
        borrower = session.query(Borrower).filter(Borrower.id == id).first()
        return borrower

def borrow_book(book_id:int, borrowed_id:int):
    with Session(engine) as session:
        borrowed_book = BorrowedBook(book_id=book_id, borrowed_id = borrowed_id)
        session.add(borrowed_book)
        session.commit()
        session.refresh(borrowed_book)
        return borrowed_book

def borrowed_books():
    with Session(engine) as session:
        books = session.query(BorrowedBook).all()
        return books




        
app = FastAPI()

#FASTAPI Functions
@app.post('/authors', )
def api_create_author(name:str, email:EmailStr=None):
    return create_author(name=name, email=email)

@app.get('/authors', response_model=list[AuthorOut])
def api_list_authors():
    return list_authors()

@app.get('/authors/{id}', response_model=AuthorOut)
def api_author_by_id(id:int):
    return author_by_id(id=id)

@app.put('/authors/{id}')
def api_update_author(id:int, name:str=None, email:EmailStr=None):
    return update_author(id=id, name=name, email=email)

@app.delete('/authors/{id}')
def api_delete_author(id:int):
    return delete_author(author_id=id)


@app.post('/books', )
def api_add_book(title:str, description:str=None, available:int=1):
    return add_book(title=title,desc = description, avail=available)

@app.get('/books', response_model = list[BookOut])
def api_get_books():
    return get_books()

@app.get('/books/{id}', response_model=BookOut)
def api_get_book_id(id:int):
    return get_book_by_id(id=id)

@app.put('/books/{id}', response_model=BookOut)
def api_update_book(id:int, title:str=None, author_id:int=None, description:str=None, available_copies:int=None):
    return update_book(id=id, title=title, description=description, author_id=author_id, available_copies=available_copies)

@app.delete('/books/{id}')
def api_delete_book(id:int):
    return delete_book(id=id)

@app.post('/borrower', response_model=BorrowerOut)
def api_create_borrower(name:str, email:EmailStr=None):
    return create_borrower(name=name, email=email)

@app.get('/borrowers', response_model=list[BorrowerOut])
def api_list_borrowers():
    return borrowers_list()

@app.get('/borrower/{id}', response_model=BorrowerOut)
def api_get_borrower_id(id:int):
    return get_borrower_by_id(id=id)

@app.post('/borrower/{borrower_id}/{book_id}')
def api_borrow_book(borrower_id:int, book_id:int):
    return borrow_book(borrower_id=borrower_id, book_id=book_id)

@app.post('/returned/{borrower_id}/{book_id}')
def api_return_book(borrowed_id:int, book_id:int):
    return returned_book(borrowed_id=borrowed_id, book_id=book_id)

@app.get('/borrowed', response_model=list[BorrowedBookOut])
def api_borrowed_books():
    return borrowed_books()