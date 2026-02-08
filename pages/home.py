from crud import get_all_products
import flet as ft
from crud import delete_product

def home(page:ft.Page):

    table = ft.DataTable(
        columns = [
            ft.DataColumn(ft.Text('name')),
            ft.DataColumn(ft.Text('description')),
            ft.DataColumn(ft.Text('price')),
            ft.DataColumn(ft.Text('delete')),
            ft.DataColumn(ft.Text('edit'))
        ],
        rows = []
    )


    def load_product():
        table.rows.clear()
        for product in get_all_products():
            table.rows.append(
                ft.DataRow(
                    cells = [
                        ft.DataCell(ft.Text(product.name)),
                        ft.DataCell(ft.Text(product.description)),
                        ft.DataCell(ft.Text(product.price)),
                        ft.DataCell(ft.IconButton(icon = ft.Icons.DELETE, data = product.id, on_click = on_delete_click)),
                        ft.DataCell(ft.IconButton(icon = ft.Icons.EDIT, data = product, on_click = lambda _: page.go(f'/edit_product?id={product.id}')))

                    ]
                )
            )


    def on_delete_click(e):
        product_id = e.control.data
        delete_product(product_id)
        load_product()
    refresh = ft.Button(ft.Text('update'), on_click = load_product)
    row = ft.Row(
        controls = [
            table,
            refresh,
            ft.Button(ft.Text('add product'), on_click = lambda _: page.go('/add_products'))
        ]
    )


    load_product()


    return ft.View(
        route = '/home',
        controls = [
            ft.AppBar(title = ft.Text('home')),
            row
        ]
    )