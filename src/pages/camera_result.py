import flet as ft
import component

def build_camera_result(id):


    with open(f"{component.get_image_path()}/{id}") as f:
        img = f.read()
        
    return ft.View(
        appbar=ft.AppBar(title=ft.Text("camera result"),bgcolor="#356859"),
        padding=0,
        bgcolor="#e8eeed",
        controls=[
            ft.Image(
                src=img,
            )
        ]
    )