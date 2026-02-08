from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

# подключение
DatabaseURL = 'postgresql://postgres:xstp351++)@localhost:5432/list'

engine = create_engine(DatabaseURL)
Sessionlocal = sessionmaker(bind=engine)

Base = declarative_base()
