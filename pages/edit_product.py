import flet as ft
from flet import CrossAxisAlignment
from crud import edit_product, get_product_by_id
from database.models import product

def edit(page:ft.Page, product_id):

    new_product = get_product_by_id(product_id)

    input_name = ft.TextField(
        value = new_product.name,
        label = 'name'
    )
    input_description = ft.TextField(
        value = new_product.description,
        label = 'description'
    )
    input_price = ft.TextField(
        value = new_product.price,
        label = 'price'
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
            edit_product(new_data)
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
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=CrossAxisAlignment.CENTER,
        spacing = 20
    )


    container = ft.Container(
        content = (
            column
        ),
        alignment=ft.Alignment.CENTER,
        expand = True

    )


    return ft.View(
        route = f'/edit_product?id={product_id}',
        controls = [
            ft.Button(ft.Text('back'), on_click = lambda _: page.go('/home')),
            container
        ]
    )