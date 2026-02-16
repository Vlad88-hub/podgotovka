from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

database = 'postgresql://postgres:xstp351++)@localhost:5432/depp'
engine = create_engine(database)
Sessionlocal = sessionmaker(bind=engine)

Base = declarative_base()