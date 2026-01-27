import flet as ft

def main(page:ft.Page):
    page.title = "title"
    input1 = ft.TextField(
        label = '1'
    )
    input2 = ft.TextField(
        label = '2'
    )
    row = ft.Row(
        [
            input1,
            input2
        ]
    )
    result = ft.Text('вывод')
    def sum(_):
        result.value = str(int(input1.value) + int(input2.value))
    page.add(
        ft.Text("Калькулятор"),
        result,
        row,
        ft.Button('сложить', on_click=sum)
    )

ft.run(main)