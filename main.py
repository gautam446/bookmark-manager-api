from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

app = FastAPI()

engine = create_engine("sqlite:///bookmarks.db")

Base = declarative_base()

Session = sessionmaker(bind=engine)

db = Session()


class Bookmark(Base):

    __tablename__ = "bookmarks"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    url = Column(String)
    category = Column(String)


Base.metadata.create_all(bind=engine)


class BookmarkData(BaseModel):

    title: str
    url: str
    category: str


@app.post("/bookmark")
def add_bookmark(data: BookmarkData):

    bookmark = Bookmark(
        title=data.title,
        url=data.url,
        category=data.category
    )

    db.add(bookmark)
    db.commit()

    return {
        "message": "Bookmark Added Successfully"
    }


@app.get("/bookmarks")
def get_bookmarks():

    return db.query(Bookmark).all()


@app.put("/bookmark/{id}")
def update_bookmark(id: int, data: BookmarkData):

    bookmark = db.query(Bookmark).filter(
        Bookmark.id == id
    ).first()

    if bookmark:

        bookmark.title = data.title
        bookmark.url = data.url
        bookmark.category = data.category

        db.commit()

        return {
            "message": "Bookmark Updated Successfully"
        }

    return {
        "message": "Bookmark Not Found"
    }


@app.delete("/bookmark/{id}")
def delete_bookmark(id: int):

    bookmark = db.query(Bookmark).filter(
        Bookmark.id == id
    ).first()

    if bookmark:

        db.delete(bookmark)
        db.commit()

        return {
            "message": "Bookmark Deleted Successfully"
        }

    return {
        "message": "Bookmark Not Found"
    }