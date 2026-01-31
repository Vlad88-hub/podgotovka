import flet as ft
from crud import get_product

def main(page:ft.Page):
    page.title = "title"
    table = ft.DataTable(
        columns = [
            ft.DataColumn(ft.Text('id')),
            ft.DataColumn(ft.Text('name')),
            ft.DataColumn(ft.Text('price'))
        ],
        rows = []
    )
    def load_products():
        table.rows.clear()
        for product in get_product():
            table.rows.append(
                ft.DataRow(
                    cells=[
                        ft.DataCell(ft.Text(product.id)),
                        ft.DataCell(ft.Text(product.name)),
                        ft.DataCell(ft.Text(product.price))
                    ]
                )
            )
        page.update()

    page.add(
        table
    )
    load_products()

ft.run(main)