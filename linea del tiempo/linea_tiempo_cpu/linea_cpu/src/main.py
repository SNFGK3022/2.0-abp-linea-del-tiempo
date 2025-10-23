import flet as ft
from datetime import datetime

def main(page: ft.Page):
    page.title = "Línea del Tiempo Interactiva"
    page.padding = 20
    page.scroll = "auto"
    
    # Datos de la línea del tiempo con videos
    eventos = [
        {
            "año": "1791-1871", 
            "titulo": "Charles Babbage", 
            "descripcion": "Conocido como el padre de la computadora, Charles Babbage fue un matemático y científico de la computación británico. Diseñó la Máquina Analítica, considerada el primer diseño de una computadora de propósito general. Aunque nunca se construyó completamente en su vida, sus conceptos sentaron las bases de la computación moderna.",
            "color": ft.Colors.BLUE,
            "video": "https://drive.google.com/uc?export=download&id=11quy5gjxoZLasWd2SvL-PSynA4JWY209"
        },
        {
            "año": "1815-1852", 
            "titulo": "Ada Lovelace", 
            "descripcion": "Ada Lovelace fue reconocida como la primera programadora de la historia. Matemática y escritora británica, trabajó en la Máquina Analítica de Charles Babbage y escribió el primer algoritmo destinado a ser procesado por una máquina. Visionó que las computadoras podrían ir más allá de los simples cálculos numéricos.",
            "color": ft.Colors.PURPLE,
            "video": "https://drive.google.com/uc?export=download&id=1evn_myd6_yyNuXtXHt5r6eqJ4H2QjgU6"
        },
        {
            "año": "1623-1662", 
            "titulo": "Blaise Pascal", 
            "descripcion": "Blaise Pascal fue matemático, físico y filósofo francés. Inventó la Pascalina en 1642, una de las primeras calculadoras mecánicas. Este dispositivo podía realizar sumas y restas de manera automática, revolucionando el cálculo matemático de su época. Sus contribuciones fueron fundamentales para el desarrollo de la computación.",
            "color": ft.Colors.ORANGE,
            "video": "https://drive.google.com/uc?export=download&id=1_fHCHd_vKIYKlZvf0XVChWRyD1i-HoRG"
        }
    ]
    
    def crear_evento(evento, index):
        # Componentes del detalle
        video_player = ft.Video(
            playlist=[ft.VideoMedia(evento["video"])],
            width=400,
            height=225,
            show_controls=True,
        ) if "video" in evento else None
        
        detalle_content = [
            ft.Text(evento["descripcion"], size=14, color=ft.Colors.WHITE70),
        ]
        
        if video_player:
            detalle_content.append(ft.Container(height=10))
            detalle_content.append(video_player)
        
        detalle = ft.Container(
            content=ft.Column(detalle_content),
            visible=False,
                animate_opacity=ft.Animation(300, "easeOut"),
        )
        
        def toggle_detalle(e):
            detalle.visible = not detalle.visible
            detalle.opacity = 1 if detalle.visible else 0
            page.update()
        
        return ft.Container(
            content=ft.Row([
                # Línea vertical y punto
                ft.Container(
                    content=ft.Column([
                        ft.Container(height=20),
                        ft.Container(
                            width=20,
                            height=20,
                            border_radius=10,
                            bgcolor=evento["color"],
                                animate_scale=ft.Animation(300, "bounceOut"),
                        ),
                        ft.Container(
                            width=4,
                            height=150 if not detalle.visible else 400,
                            bgcolor=ft.Colors.GREY_700 if index < len(eventos) - 1 else ft.Colors.TRANSPARENT,
                                animate_size=ft.Animation(300, "easeOut"),
                        ),
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                    width=50,
                ),
                # Contenido del evento
                ft.Container(
                    content=ft.Column([
                        ft.Text(evento["año"], size=20, weight=ft.FontWeight.BOLD, color=evento["color"]),
                        ft.Text(evento["titulo"], size=16, weight=ft.FontWeight.W_500),
                        ft.Text("👁️ Click para ver más", size=12, color=ft.Colors.GREY_400, italic=True),
                        detalle,
                    ]),
                    padding=10,
                    border_radius=10,
                    bgcolor=ft.Colors.ON_SURFACE_VARIANT,
                    expand=True,
                    on_click=toggle_detalle,
                        animate=ft.Animation(300, "easeOut"),
                )
            ], spacing=10),
            margin=ft.margin.only(bottom=10),
        )
    
    # Crear la línea del tiempo
    timeline = ft.Column([
        ft.Text("Historia de la Computación", size=30, weight=ft.FontWeight.BOLD),
        ft.Text("Pioneros de la Era Digital", size=16, color=ft.Colors.GREY_400),
        ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
        *[crear_evento(evento, i) for i, evento in enumerate(eventos)]
    ])
    
    page.add(timeline)

ft.app(target=main)
