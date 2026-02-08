from urllib.parse import urlparse, parse_qs
import flet as ft
from pages.add_product import add_products
from pages.login import login
from pages.home import home
from pages.edit_product import edit

async def route(page:ft.Page):
    page.views.clear()
    parsed = urlparse(page.route)
    path = parsed.path
    query = parse_qs(parsed.query)
    if path == '/':
        page.views.append(login(page))

    elif path == '/home':
        page.views.append(home(page))

    elif path == '/add_products':
        page.views.append(add_products(page))

    elif path == '/edit_product':
        product_id = query.get('id', [None])[0]
        page.views.append(edit(page, product_id))

    page.update()
