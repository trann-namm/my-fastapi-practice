import csv
from datetime import datetime
from src.models.library_models import Base, Book
from src.utils.db_utils import engine, SessionLocal


def init_db():  # init_database.py
    Base.metadata.drop_all(engine)  # Xóa hết bảng hiện tại
    Base.metadata.create_all(engine)  # Tạo lại theo model Python mới nhất


def load_books_from_csv(path="test_data/books.csv"):
    session = SessionLocal()
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter=";")
        books = []
        for row in reader:

            book = Book(
                isbn=row["ISBN"],
                title=row["Book-Title"],
                author=row["Book-Author"],
                year=(
                    int(row["Year-Of-Publication"])
                    if row["Year-Of-Publication"].isdigit()
                    else None
                ),
                publisher=row["Publisher"],
                image_url_s=row["Image-URL-S"],
                image_url_m=row["Image-URL-M"],
                image_url_l=row["Image-URL-L"],
            )
            books.append(book)
            session.add(book)
        session.commit()
    session.close()


if __name__ == "__main__":
    init_db()
    load_books_from_csv()
