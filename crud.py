from db import Sessionlocal, Product

def get_product():
    with Sessionlocal() as db:
        return db.query(Product).all()
