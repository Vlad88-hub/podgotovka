import flet as ft

def home(page:ft.Page):
    return ft.View(
        route = '/home',
        controls = [
            ft.AppBar(title = ft.Text('home'))
        ]
    )