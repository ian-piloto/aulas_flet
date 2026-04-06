import flet as ft


def main(page: ft.Page):
    # Variável com a imagem certa
    imagem_correta = "Golden Experience Requiem"

    # Texto para feedback
    mensagem = ft.Text(
        "Qual o Stand mais forte",
        text_align=ft.TextAlign.CENTER,
        size=20,
        height=50
    )

    # Função Jogar
    def jogar(e):
        imagem_selecionada = e.control.content.value
        if imagem_selecionada == imagem_correta:
            e.control.bgcolor = ft.Colors.GREEN_200
            e.control.image.opacity = 0.3
            e.control.content.value = "✅"
            e.control.content.size = 40
            mensagem.value = f"Parabéns! {imagem_correta} é o Golden Experience Requiem."
        else:
            e.control.bgcolor = ft.Colors.RED_200
            e.control.image.opacity = 0.3
            e.control.content.value = "❌"
            e.control.content.size = 40
            mensagem.value = f"Errado o Wonder of U não é o stand mais forte. Tente de novo."

        container_ger.on_click = None
        container_wou.on_click = None

        btn_jogar_novamente.visible = True

        page.update()

    # Função Jogar Novamente
    def jogar_novamente(e):
        btn_jogar_novamente.visible = False
        mensagem.value = f"selecione o {imagem_correta}"

        container_ger.image.opacity = 1.0
        container_ger.on_click = jogar
        container_ger.content.size = 0
        container_ger.content.value = "Golden Experience Requiem"

        container_wou.image.opacity = 1.0
        container_wou.on_click = jogar
        container_wou.content.size = 0
        container_wou.content.value = "Wonder of U"

        page.update()

    # Container Ger
    container_ger = ft.Container(
        content=ft.Text(
            "Golden Experience Requiem",
            size=0
        ),
        image=ft.DecorationImage(
            src="images/GoldExperienceRequiem.png",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )

    # Container Wonder of U
    container_wou = ft.Container(
        content=ft.Text(
            "Wonder of U",
            size=0
        ),
        image=ft.DecorationImage(
            src="images/WonderofU.png",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )

    # Botão "Jogar Novamente"
    btn_jogar_novamente = ft.Button(
        "Jogar Novamente",
        visible=False,
        on_click=jogar_novamente
    )

    page.add(
        ft.Column(
            [
                ft.Text(
                    "Selecione a imagem certa",
                    size=24,
                    weight="bold"
                ),
                mensagem,
                ft.Row(
                    [
                        container_ger,
                        container_wou
                    ],
                    alignment=ft.MainAxisAlignment.CENTER
                ),
                btn_jogar_novamente
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20
        )
    )


ft.run(main)
