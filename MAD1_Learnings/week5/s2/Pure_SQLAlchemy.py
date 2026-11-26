# ye screencast 5.2 hai, jisme pure SQLAlchemy code likha gya hai, na-ki Python-SQLAlchemy

import sqlalchemy
from sqlalchemy import create_engine
from sqlalchemy import Table, Column, Integer, String, ForeignKey
from sqlalchemy import select

from sqlalchemy.orm import Session
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()

class User(Base):
    __tablename__ = 'user'
    user_id = Column(Integer, autoincrement=True, primary_key=True)
    username = Column(String, unique=True)
    email = Column(String, unique=True)

class Article(Base):
    __tablename__ = 'article'
    article_id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String)
    content = Column(String)
    authors = relationship("User", secondary="article_authors") # article.authors() shortcut ke liye kiya 

class ArticleAuthors(Base):
    __tablename__ = 'article_authors'
    user_id = Column(Integer, ForeignKey("user.user_id"), primary_key=True, nullable=False)
    article_id = Column(Integer, ForeignKey("article.article_id"), primary_key=True, nullable=False)

engine = create_engine("sqlite:///./testdb.sqlite3")

# if __name__ == '__main__':
#     stmt = select(User)
#     print("------------ QUERY ------------")
#     print(stmt)

#     with engine.connect() as conn:
#         print("------------ RESULT ------------")
#         for row in conn.execute(stmt):
#             print(row)

# • Screencast ke agle part par chalna hai (jahan professor Session use karke naya data insert aur commit karte hain)
# if __name__ == '__main__':
#     with Session(engine) as session:
#         articles = session.query(Article).filter(Article.article_id == 1).all()
#         for article in articles:
#             # print(article.title)
#             print("Article : {} ".format(article.title))
#             for author in article.authors:
#                 print("Author : {}" .format(author.username))

if __name__ == '__main__':
    with Session(engine, autoflush=False) as session:
        session.begin()
        try:
            article = Article(title="my new article", content="my new article content")
            session.add(article)
            session.flush()

            print(article.article_id)
            article_authors = ArticleAuthors(user_id=1, article_id=article.article_id)
            session.add(article_authors)
        except:
            print("Rolling back")
            session.rollback()
            raise
        else:
            print("Commit")
            session.commit()
