"""Aplicação One Piece com Flet."""
# pylint: disable=too-many-function-args, unexpected-keyword-arg
import flet as ft


def main(page: ft.Page):
    """Função principal da aplicação."""
    
    def mostrar_msg(_):
        """Exibe mensagem do Luffy."""
        page.add(
            ft.Text(
                value="Eu vou ser o rei dos piratas!",
                size=24
            )
        )
        
        page.add(
            ft.Text(
                value="Olá, eu sou o Monkey D. Luffy, o protagonista do anime One Piece. Eu sou um jovem pirata que tem o sonho de encontrar o tesouro lendário conhecido como One Piece e me tornar o Rei dos Piratas. Eu sou conhecido por minha determinação inabalável, minha força incrível e minha habilidade de esticar meu corpo como borracha graças ao poder da fruta Gomu Gomu no Mi. Junte-se a mim em minha jornada épica pelos mares em busca do One Piece!"
            )
        )
        
        page.add(
            ft.Row(
                controls=[
                    ft.Image(src="images/luffy.jpg", width=400, height=400)
                ],
                alignment=ft.MainAxisAlignment.CENTER
            )
        )
    
    page.add(
        ft.Row(
            controls=[
                ft.Button(
                    content=ft.Text("Clique para ver a história do Luffy!"),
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