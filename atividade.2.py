"""Aplicação One Piece com Flet."""
# pylint: disable=too-many-function-args, unexpected-keyword-arg
import flet as ft


def main(page: ft.Page):
    """Função principal da aplicação."""
    
    def mostrar_msg(_):
        """Exibe mensagem do Luffy."""
        page.add(
            ft.Text(
                value="Somos brabos!",
                size=24
            )
        )
        
        page.add(
            ft.Text(
                value="Olá, somos negros jovens"
            )
        )
        
        page.add(
            ft.Row(
                controls=[
                    ft.Image(src="images/unnamed (18).png", width=400, height=400)
                ],
                alignment=ft.MainAxisAlignment.CENTER
            )
        )
    
    page.add(
        ft.Row(
            controls=[
                ft.Button(
                    content=ft.Text("Clique para ver a história dos brabos!"),
                    on_click=mostrar_msg,
                    width=500,
                    color="white",
                    bgcolor="blue"
                )
            ],
            alignment=ft.MainAxisAlignment.CENTER
        )
    )

        
ft.app(target=main)