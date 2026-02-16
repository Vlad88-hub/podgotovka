from urllib.parse import urlparse, parse_qs
import flet as ft
from pages.login import login
from pages.home import home
from pages.add_product import add_new_product
from pages.edit_product import edit_product


async def route(page:ft.Page):

    page.views.clear()
    parsed = urlparse(page.route)
    path = parsed.path
    query = parse_qs(parsed.query)
    if path == '/':
        page.views.append(login(page))
    elif path == '/home':
        page.views.append(home(page))
    elif path == '/add_product':
        page.views.append(add_new_product(page))
    elif path == '/edit_product':
        product_id = query.get('id', [None])[0]
        page.views.append(edit_product(page, product_id))

    page.update()

