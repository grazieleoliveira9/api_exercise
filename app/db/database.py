from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
import os
from dotenv import load_dotenv

load_dotenv()

url = os.environ.get("DATABASE_URL")

if url is None: 
    raise ValueError("DATABASE_URL environment variable is not set. Please set it in your .env " \
    "file or environment variables.")

engine=create_engine(url)

SessionLocal = sessionmaker(autocommit=False, 
                            autoflush=False, 
                            bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()