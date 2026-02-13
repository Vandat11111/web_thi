from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv

load_dotenv()

# Lấy URL kết nối từ biến môi trường hoặc sử dụng mặc định cho XAMPP
SQLALCHEMY_DATABASE_URL = os.getenv(
    "DATABASE_URL", "mysql+mysqlconnector://root:@localhost/du_lieu_web_thi")

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
