from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from config import DB_USER, DB_PASSWORD, DB_HOST, DB_NAME

DATABASE_URL =f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}"

engine =create_engine(DATABASE_URL)

SessionLocal =sessionmaker(bind=engine)

Base =declarative_base()