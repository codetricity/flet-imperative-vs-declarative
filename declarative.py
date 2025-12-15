import flet as ft


@ft.component
def App():
    clicked, set_clicked = ft.use_state(False)
    return ft.Column(
        controls=[
            ft.Text("Hello, Bob" if clicked else "Hello, Craig", size=40, color="blue"),
            ft.Button(
                "Change Name",
                style=ft.ButtonStyle(text_style=ft.TextStyle(size=40)),
                on_click=lambda e: set_clicked(True),
            ),
        ]
    )


def main(page: ft.Page):
    page.render(App)


if __name__ == "__main__":
    ft.run(main)
