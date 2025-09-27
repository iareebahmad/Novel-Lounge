from sqlmodel import SQLModel, Session, create_engine

sqlite_file_name = "novel_lounge.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

engine = create_engine(sqlite_url,echo=True)

def create_db_and_tables():
    from .models import User, Book, Review
    #Initialize the db
    SQLModel.metadata.create_all(engine)

# Creating workspace for db
def get_session():
    with Session(engine) as session:
        yield session
