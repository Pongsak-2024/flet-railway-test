import os
import flet as ft

def main(page: ft.Page):
    page.title = "Flet Railway Test"

    page.add(
        ft.Text("Hello Flet on Railway!", size=30)
    )

port = int(os.environ.get("PORT", 8550))

ft.run(
    main,
    view=ft.AppView.WEB_BROWSER,
    host="0.0.0.0",
    port=port
)