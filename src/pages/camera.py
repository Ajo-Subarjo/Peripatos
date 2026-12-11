import flet as ft
import component



def build_camera_view():

    return ft.View(
        route="/Camera",
        appbar=ft.AppBar(
            title=ft.Text("Camera"),
            bgcolor="#356859",
            color="#e1eeee",
        )
    )