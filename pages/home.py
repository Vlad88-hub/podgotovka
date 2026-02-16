import flet as ft
from crud import get_product_all, delete_product

def home(page:ft.Page):

    table = ft.DataTable(
        columns = [
            ft.DataColumn(ft.Text('id')),
            ft.DataColumn(ft.Text('name')),
            ft.DataColumn(ft.Text('description')),
            ft.DataColumn(ft.Text('prise')),
            ft.DataColumn(ft.Text('delete')),
            ft.DataColumn(ft.Text('edit'))
        ],
        rows = []
    )

    def load_product():
        table.rows.clear()
        for product in get_product_all():
            table.rows.append(
                ft.DataRow(
                    cells = [
                        ft.DataCell(ft.Text(product.id)),
                        ft.DataCell(ft.Text(product.name)),
                        ft.DataCell(ft.Text(product.description)),
                        ft.DataCell(ft.Text(product.price)),
                        ft.DataCell(ft.IconButton(icon = ft.Icons.DELETE, data = product.id, on_click = delete)),
                        ft.DataCell(ft.IconButton(icon = ft.Icons.EDIT, data = product, on_click = lambda _: page.go(f'/edit_product?id={product.id}')))
                    ]
                )
            )
        page.update()


    def delete(e):
        product = e.control.data
        delete_product(product)
        load_product()


    refrash = ft.Button(ft.Text('update'), on_click = load_product)
    add_product = ft.Button(ft.Text('add'), on_click = lambda _: page.go('/add_product'))

    row = ft.Row(
        controls = [
            table,
            refrash,
            add_product
        ]
    )

    load_product()

    return ft.View(
        route = '/home',
        controls = [
            row
        ]
    )