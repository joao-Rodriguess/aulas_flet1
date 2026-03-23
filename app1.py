"""Aplicação Flet com botões interativos."""
# pylint: disable=too-many-function-args, unexpected-keyword-arg
import flet as ft
from sympy import content


def main(page: ft.Page):
    """Função principal da aplicação."""
    def btn(_):
        """Callback ao clicar no botão."""
        page.add(
            ft.Text("Voce clicou no botao!")
        )

    def change_bg(_):
        """Muda a cor de fundo para amarelo."""
        page.bgcolor = "gray"
        page.update()

    page.add(
        ft.Text("Bem-Vindo ao meu app!", size=24, color="black", weight=ft.FontWeight.BOLD),
        ft.Text("Este é um texto menor!", size=16, color="black", weight=ft.FontWeight.NORMAL),
        ft.Button(
            content=ft.Text("Clique aqui!")
        ),
        ft.Button(
            content=ft.Text("Clique aqui!",bgcolor="ORANGE", color="white", width=150, height=50),
            bgcolor="ORANGE",
            on_click=btn
        ),
        ft.Button(
            content=ft.Text("Btn desativado"),
            color="black",
            disabled=True,
            on_click=change_bg
        ),
        ft.Button(
            content=ft.Text("Btn com icone"),
            icon=ft.Icons.SAVE,
            icon_color=ft.Colors.BLUE_600,
            on_click=btn
        )
    ),
    
    page.add(
        ft.Image(src="https://upload.wikimedia.org/wikipedia/commons/7/70/Front_view_of_a_resting_Canis_lupus_ssp.jpg", width=200)
    )


ft.run(main)
