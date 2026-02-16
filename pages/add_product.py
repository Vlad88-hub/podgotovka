import flet as ft
from crud import add_product
from database.models import product

def add_new_product(page:ft.Page):

    input_name = ft.TextField(
        label = 'name'
    )
    input_description = ft.TextField(
        label='description'
    )
    input_price = ft.TextField(
        label='price'
    )

    def add_products(_):
        try:
            price = float(input_price.value)
            new_product = product(
                name=input_name.value,
                description=input_description.value,
                price=price
            )
            add_product(new_product)
            page.go('/home')
        except Exception as ex:
            print(ex)

    back = ft.Button(ft.Text('back'), on_click = lambda _: page.go('/home'))

    column = ft.Column(
        controls = [
            input_name,
            input_description,
            input_price,
            ft.Button(ft.Text('add'), on_click = add_products)
        ],
        expand = True,
        alignment = ft.MainAxisAlignment.CENTER,
        horizontal_alignment = ft.CrossAxisAlignment.CENTER,
        spacing = 20
    )
    container = ft.Container(
        content = (
            column
        ),
        expand = True,
        alignment = ft.Alignment.CENTER
    )

    return ft.View(
        route = '/add_product',
        controls = [
            back,
            container
        ]
    )