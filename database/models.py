from sqlalchemy import Column, Integer, String, Float
from database.db import Base


class user(Base):
    __tablename__ = 'user'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=True)
    password = Column(String, nullable=True)
    role = Column(String, nullable=True)

class product(Base):
    __tablename__ = 'product'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=True)
    description = Column(String, nullable=True)
    price = Column(Float, nullable=True)

