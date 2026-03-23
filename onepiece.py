import flet as ft

def main(page: ft.Page):
    def mostrar_mensagem(e):
        page.add(
            ft.Text("Eu vou ser o Rei dos Piratas!")
        )
        
    page.add(
        ft.Text("Olá, meu nome é Luffy!"),
        ft.Image(
            src="images/luffy.webp",
            height=200
        ),
        ft.Button(
            content="Clique Aqui",
            on_click=mostrar_mensagem
        )           
    )

ft.app(target=main)