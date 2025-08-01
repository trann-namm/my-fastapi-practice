from sqlalchemy import Column, Integer, String, Date, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()


class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, autoincrement=True)
    isbn = Column(String(20), nullable=False)
    title = Column(String(255), nullable=False)
    author = Column(String(255), nullable=True)
    year = Column(Integer, nullable=True)
    publisher = Column(String(255), nullable=True)
    image_url_s = Column(String(255), nullable=True)
    image_url_m = Column(String(255), nullable=True)
    image_url_l = Column(String(255), nullable=True)

    rentals = relationship("Rental", back_populates="book")


class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    full_name = Column(String)
    email = Column(String)
    phone_number = Column(String)

    rentals = relationship("Rental", back_populates="user")


class Rental(Base):
    __tablename__ = "rentals"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    book_id = Column(Integer, ForeignKey("books.id"))
    rent_date = Column(Date)
    return_date = Column(Date, nullable=True)
    is_returned = Column(Boolean, default=False)

    user = relationship("User", back_populates="rentals")
    book = relationship("Book", back_populates="rentals")
