import flet as ft

from crud import get_user_by_name

def login(page:ft.Page):

    input1 = ft.TextField(
        label = 'name'
    )
    input2 = ft.TextField(
        label = 'password'
    )


    def login_click(_):
        try:
            user = get_user_by_name(input1.value)
            if input2.value == user.password:
                page.go('/home')
        except Exception as ex:
            print(ex)


    column = ft.Column(
        controls = [
            input1,
            input2,
            ft.Button(ft.Text('login'), on_click=login_click)
        ],
        expand = True,
        alignment = ft.MainAxisAlignment.CENTER,
        horizontal_alignment = ft.CrossAxisAlignment.CENTER,
        spacing = 20
    )


    container = ft.Container(
        content=(
            column
        ),
        alignment=ft.Alignment.CENTER,
        expand=True
    )

    return ft.View(
        route = '/',
        controls = [
            ft.AppBar(title = ft.Text('login')),
            container
        ]
    )
