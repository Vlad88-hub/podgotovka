import flet as ft
from routes import route
from database.init_db import init_db

async def main(page:ft.Page):
    page.title = 'title'
    async def on_route_change():
        await route(page)
    page.on_route_change = on_route_change
    await route(page)

init_db()
ft.run(main)