import flet as ft


def main(page: ft.Page):
    page.scroll = ft.ScrollMode.AUTO

    page.add(
        ft.Image(
            src="images/Paisagem-1.jpg"
        ),
        ft.Container(
            content=ft.Text("Paisagem", color=ft.Colors.WHITE),
            image=ft.DecorationImage(
                src="images/Paisagem-1.jpg",
                fit=ft.BoxFit.COVER
            ),
            bgcolor=ft.Colors.BLUE,
            width=300,
            height=600,
            alignment=ft.Alignment(0, 0)
        )

    )


ft.run(main)
