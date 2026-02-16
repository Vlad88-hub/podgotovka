import flet as ft
from crud import get_user_by_email


def login(page:ft.Page):

    input_name = ft.TextField(
        label = 'name'
    )
    input_password = ft.TextField(
        label = 'Password'
    )

    def login_click(_):
        try:
            user = get_user_by_email(input_name.value)
            if input_password.value == user.password:
                page.go('/home')
        except Exception as ex:
            print(ex)

    column = ft.Column(
        controls = [
            input_name,
            input_password,
            ft.Button(ft.Text('login'), on_click = login_click)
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
        alignment = ft.Alignment.CENTER,
    )

    return ft.View(
        route = '/',
        controls = [
            container
        ]
    )

