from sqlalchemy import create_engine, text
from config import DB_USER, DB_PASSWORD, DB_HOST, DB_NAME

DEFAULT_DB_URL =f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/postgres"

engine =create_engine(DEFAULT_DB_URL, isolation_level="AUTOCOMMIT")

with engine.connect() as conn:
    conn.execute(text(f"CREATE DATABASE {DB_NAME}"))

print("Database created")    