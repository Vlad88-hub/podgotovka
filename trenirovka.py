from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

DatabaseURL = 'postgresql://postgres:xstp351++)@localhost:5432/list'
engine = create_engine(DatabaseURL)
Sessionlocal = sessionmaker(bild=engine)
Base = declarative_base()

class Product(Base):
    __tablename__ = 'product'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    price = Column(Integer, nullable=False)

def init_db():
    Base.metadata.create_all()