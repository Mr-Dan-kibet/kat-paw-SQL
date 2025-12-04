import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from lib.models.base import Base

# Absolute base dir of the project (the folder above 'lib')=> used to ensure that even if main.py is moved it always gets the right path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE_DIR, "db", "katpaw.db")

DATABASE_URL = f"sqlite:///{DB_PATH}"

engine = create_engine(
    DATABASE_URL,
    echo=False, # Set to False to avoid SQL logging in console
    connect_args={"check_same_thread": False}
)

Session = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(engine)
