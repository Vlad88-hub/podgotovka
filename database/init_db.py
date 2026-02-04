from database.db import Base, engine
from database import models

def init_db():
    Base.metadata.create_all(engine)