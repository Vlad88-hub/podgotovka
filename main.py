import flet as ft
from database.init_db import init_db
from route import route

async def main(page:ft.Page):

    page.title = 'title'

    async def on_route_change():
        await route(page)

    page.on_route_change = on_route_change

    await route(page)


if __name__ == "__main__":
    init_db()
    ft.run(main)