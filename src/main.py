import flet as ft

from views.setup import build_setup


async def main(page: ft.Page):
    page.title = "ShamCash"
    page.theme = ft.Theme(color_scheme_seed=ft.Colors.INDIGO)
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#1B1D2E"
    page.padding = 0
    page.rtl = True
    page.add(build_setup())


ft.run(main)
