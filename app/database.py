# app/database.py

from sqlmodel import Session, create_engine, SQLModel
import os
sqlite_url = os.getenv("SQLITE_URL", "sqlite:////code/database/database.db")

#echoはログが出る
engine = create_engine(sqlite_url, connect_args = {"check_same_thread":False}, echo=True)

def create_database_table():
    SQLModel.metadata.create_all(engine)


# DB操作があるエンドポイントでDependsを使って呼び出すことでDB操作ができるようになる
def get_session():
    with Session(engine) as session:
        yield session