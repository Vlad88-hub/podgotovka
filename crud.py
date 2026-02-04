from oauthlib.uri_validate import query

from database.db import Sessionlocal
from database.models import user

def get_user_by_name(name):
    with Sessionlocal() as db:
        userr = db.query(user).filter(user.name == name).first()
        return userr