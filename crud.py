from database.db import Sessionlocal
from database.models import user, product
from sqlalchemy import delete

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

def delete_product(product_id):
    with Sessionlocal() as db:
        db.execute(delete(product).where(product.id == product_id))
        db.commit()

def edit_product(new_data:product):
    with Sessionlocal() as db:
        new_product = db.query(product).filter(product.id == new_data.id).first()
        new_product.name = new_data.name
        new_product.description = new_data.description
        new_product.price = new_data.price
        db.commit()

def get_product_by_id(product_id):
    with Sessionlocal() as db:
        return db.query(product).filter(product.id == product_id).first()