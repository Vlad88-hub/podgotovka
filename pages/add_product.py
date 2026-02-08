import flet as ft
from crud import create_product

def add_products(page:ft.Page):

    input_name = ft.TextField(
        label = 'name'
    )
    input_description = ft.TextField(
        label = 'description'
    )
    input_price = ft.TextField(
        label = 'price'
    )


    def add_new_product(_):
        try:
            price = float(input_price.value)
            create_product(input_name.value, input_description.value, price)
        except Exception as ex:
            print(ex)


    add = ft.Button(ft.Text('add'), on_click = add_new_product)


    column = ft.Column(
        controls=[
            input_name,
            input_description,
            input_price,
            add
        ],
        expand=True,
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=20
    )


    container = ft.Container(
        content=(
            column
        ),
        alignment=ft.Alignment.CENTER,
        expand=True
    )


    return ft.View(
        route = '/add_products',
        controls = [
            ft.Button(ft.Text('back'), on_click = lambda _: page.go('/home')),
            container
        ]

    )