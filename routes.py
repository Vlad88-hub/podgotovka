import flet as ft
from pages.login import login
from pages.home import home

async def route(page:ft.Page):
    page.views.clear()
    if page.route == '/':
        page.views.append(login(page))
    elif page.route == '/home':
        page.views.append(home(page))
    page.update()
