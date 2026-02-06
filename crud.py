from database.db import Sessionlocal
from database.models import user, product

def get_user_by_name(name):
    with Sessionlocal() as db:
        userr = db.query(user).filter(user.name == name).first()
        return userr

def get_all_products():
    with Sessionlocal() as db:
        return db.query(product).all()

def create_product(name, description, price):
    with Sessionlocal() as db:
        new_product = product(
            name = name,
            description = description,
            price = price
        )
        db.add(new_product)
        db.commit()
