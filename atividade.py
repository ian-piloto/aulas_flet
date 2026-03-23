import flet as ft

def main(page: ft.Page):
    def mostrar_mensagem(e):
        page.add(
            ft.Text("MUDA MUDA MUDA MUDA MUDA")
        )
        
    page.add(
        ft.Text("Eu, Giorno Giovanna, tenho um sonho: tornar-me um Gang-Star para trazer justiça às ruas de Nápoles."),
        ft.Image(
            src="images/(MUDA_MUDA_MUDA).png",
            height=200
        ),
        ft.Button(
            content="Utilize o Barrage",
            on_click=mostrar_mensagem
        )           
    )

ft.app(target=main)