from sqlmodel import SQLModel,create_engine, Session

sqlite_file = "novel_lounge.db"
sqlite_url = f"sqlite:///{sqlite_file}"

engine = create_engine(sqlite_url, echo=True)

def create_db_and_tables():
    from backend.main import Book
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session