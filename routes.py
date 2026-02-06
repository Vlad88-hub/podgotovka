import flet as ft

from pages.add_product import add_products
from pages.login import login
from pages.home import home

async def route(page:ft.Page):
    page.views.clear()
    if page.route == '/':
        page.views.append(login(page))
    elif page.route == '/home':
        page.views.append(home(page))
    elif page.route == '/add_products':
        page.views.append(add_products(page))
    page.update()
