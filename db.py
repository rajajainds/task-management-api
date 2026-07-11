from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# Replace with your actual postgres credentials
DATABASE_URL = "postgresql://postgres:yourpassword@localhost:5432/taskdb"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()


# This is your actual database table
class TaskModel(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(String(500), nullable=True)
    status = Column(String(20), nullable=False, default="pending")


# Creates the table if it doesn't exist
def init_db():
    Base.metadata.create_all(bind=engine)


# Dependency — gives a db session, closes it after every request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
