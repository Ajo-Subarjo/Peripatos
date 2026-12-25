import math
import flet as ft
import flet_permission_handler as fph
import flet_camera as fc
import component




def build_camera_view():
    state = {
        "ready": False,
        # "landscape": False
    }


    ph = fph.PermissionHandler()

    preview = fc.Camera(
        expand=True,
        preview_enabled=True,
        scale=ft.Scale(scale_y=1.06)
    )

    def check_orientation(e):
        
        ax, ay, az = abs(e.x), abs(e.y), abs(e.z)

        if az > max(ax, ay):
            return

        is_landscape = ax > ay

        # state["landscape"] = is_landscape
        
        camera_button.disabled = not (is_landscape and state["ready"])
        status.visible = not is_landscape

        # if camera_navbar.page:
        #     camera_navbar.update()
        #     status.update()



    accel = ft.Accelerometer(
        enabled=True,
        interval=ft.Duration(milliseconds=200),
        on_reading=check_orientation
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

        state["ready"] = True

    async def capture_picture(e):
        print("clicked")

        camera_button.disabled = True

        data = await preview.take_picture()
        await preview.pause_preview()
        component.temp_image = data
        component.get_nav("on_camera_captured")

        state["ready"] = False

        # component.page.update()

    async def resume(e):
        await preview.resume_preview()
        component.page.update()
        

    camera_button = ft.Container(
        disabled=True,
        width=102,
        height=124,
        alignment=ft.Alignment.TOP_CENTER,
        border_radius=32,
        offset=ft.Offset(0, -0.35),
        bgcolor="#c5dad4",
        content=ft.Image(
            src='icon/camera_icon.svg',
            rotate= math.radians(90),
            color="#356859",
            width=128,
            height=128,
        ),
        on_click=capture_picture
    )

    status = ft.Container(
        content=ft.Text(
            "turn your phone sideways",
            size=65
        )
    )



    def build_camera_navbar():

        return ft.Container(
            bgcolor="#ffffff",
            height=90,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_AROUND,
                controls=[
                    component.get_wildex_navbar(),
                    camera_button,
                    component.get_journal_navbar(),
                
                ]
            )
        )




    view = ft.View(
        route="/Camera",
        services=[accel,ph],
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
                                preview,status
                            ]
                        ),
                        build_camera_navbar(),
                    ]
                )
            )
        ]
    )

    
    return view, init_camera



