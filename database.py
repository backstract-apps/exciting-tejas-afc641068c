

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-b7fb856eed724b6e841213750ea47199-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njc2OTAzMDksInAiOnsicm9hIjp7Im5zIjpbImM4MTE3Nzg1LWZjNGYtNGZlNy1hYzY4LWYyZWRlYTgxZGRkYSJdfSwicnciOnsibnMiOlsiYzgxMTc3ODUtZmM0Zi00ZmU3LWFjNjgtZjJlZGVhODFkZGRhIl19fSwicmlkIjoiODRiMzdmOGYtMThlZi00ZDZkLWIzNTktYWFkZDBjYWI5ZDhhIn0.mYmStWSSrR_8i97uQMLjA7FIOJX7t1MB7miRiYw-7mfOOsqPie4OpglZsl7nQI9OavoeYbQ835ufG6EiGiEwCg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

