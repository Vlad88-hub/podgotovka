from database.db import Base, engine
from database.models import *

def init_db():
    Base.metadata.create_all(engine)
