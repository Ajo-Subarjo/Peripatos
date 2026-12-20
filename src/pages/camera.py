import os
import time
import flet as ft
import flet_permission_handler as fph
import flet_camera as fc
import component


ready = False



def build_camera_view():
    image_dir = component.get_image_path()
    os.makedirs(image_dir, exist_ok=True)


    ph = fph.PermissionHandler()

    preview = fc.Camera(
        expand=True,
        preview_enabled=True,
    )

    async def init_camera(e=None):
        if await ph.request(fph.Permission.CAMERA) != fph.PermissionStatus.GRANTED:
            print("permission granted")
            component.page.update()
            return

        cameras = await preview.get_available_cameras()
        if cameras:
            await preview.initialize(
                description=cameras[0],
                resolution_preset= fc.ResolutionPreset.MEDIUM,
                enable_audio=False
            )

    async def capture_picture(e):
        data = await preview.take_picture()
        await preview.pause_preview()
        name = time.time()

        path = os.path.join(image_dir, f"{name}.jpg")
        print(path)

        with open(path, 'wb') as f:
            f.write(data)

        # component.page.update()

    async def resume(e):
        await preview.resume_preview()
        component.page.update()
        

    def get_camera_navbar():
        return ft.Container(
            width=102,
            height=72,
            alignment=ft.Alignment.TOP_CENTER,
            border_radius=32,
            offset=ft.Offset(0, -0.35),
            bgcolor="#c5dad4",
            content=ft.Image(
                src='icon/camera_icon.svg',
                color="#356859",
                width=128,
                height=128,
            ),
            on_click=capture_picture
        )



    def build_camera_navbar():

        return ft.Container(
            bgcolor="#ffffff",
            
            height=70,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_AROUND,
                controls=[
                    component.get_wildex_navbar(),
                    get_camera_navbar(),
                    component.get_journal_navbar(),
                
                ]
            )
        )




    view = ft.View(
        route="/Camera",
        appbar=ft.AppBar(
            title=ft.Text("Camera"),
            bgcolor="#356859",  
            color="#e1eeee",
        ),
        padding=0,
        controls=[
            ft.SafeArea(
                expand=True,
                content=ft.Column(
                    expand=True,
                    controls=[
                        ft.Stack(
                            expand=True,
                            controls=[
                                preview,
                            ]
                        ),
                        build_camera_navbar(),
                    ]
                )
            )
        ]
    )

    
    return view, init_camera



