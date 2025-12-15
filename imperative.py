import flet as ft


def main(page: ft.Page):
    label = ft.Text("Hello, Craig", size=40, color="blue")
    button = ft.Button(
        "Change Name", style=ft.ButtonStyle(text_style=ft.TextStyle(size=40))
    )
    page.add(label, button)

    def on_click(e):
        label.value = "Hello, Bob"
        # imperative update
        page.update()

    button.on_click = on_click


if __name__ == "__main__":
    ft.run(main)
