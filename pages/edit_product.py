import flet as ft
from crud import get_product_id, edit_products
from database.models import product

def edit_product(page:ft.Page, product_id):

    new_product = get_product_id(product_id)

    input_name = ft.TextField(
        value = new_product.name,
        label='name'
    )
    input_description = ft.TextField(
        value = new_product.description,
        label='description'
    )
    input_price = ft.TextField(
        value = new_product.price,
        label='price'
    )

    def click_edit_product(_):
        try:
            price = float(input_price.value)
            new_data = product(
                id = new_product.id,
                name = input_name.value,
                description = input_description.value,
                price = price
            )
            edit_products(new_data)
            page.go('/home')
        except Exception as ex:
            print(ex)

    edit_button = ft.Button(ft.Text('edit'), on_click = click_edit_product)

    column = ft.Column(
        controls = [
            input_name,
            input_description,
            input_price,
            edit_button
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
        route = '/edit_product',
        controls = [
            container,
            ft.Button(ft.Text('back'), on_click = lambda _: page.go('/home'))
        ]
    )

