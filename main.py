"""Aplicação Flet com fundo vermelho e texto centralizado."""
# pylint: disable=too-many-function-args, unexpected-keyword-arg
import flet as ft


def main(page: ft.Page):
    """Função principal da aplicação."""
    page.title = "Meu App Flet"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.bgcolor = "red"
    page.add(ft.Text(value="Aqui voce pode criar o que quiser!"))
    

ft.app(target=main)
