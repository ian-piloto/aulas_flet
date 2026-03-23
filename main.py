import flet as ft
# impora a biblioteca flet e cria um apelido

def main(page: ft.Page):
    page.title = "Meu Primeiro App Flet" # define o título da página
    page.bgcolor = "blue" # define a cor de fundo da página
    page.vertical_alignment = ft.MainAxisAlignment.CENTER # alinha o conteúdo verticalmente ao centro
    page.horizontal_alignment = ft.MainAxisAlignment.CENTER # alinha o conteúdo verticalmente ao centro
    page.add(
        ft.Text("Bem-Vindo ao meu app!"),
        ft.Text("Aqui você pode criar o que quiser")
    )
ft.run(main)