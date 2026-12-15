import os
import flet as ft
import flet_permission_handler as fph
import flet_camera as fc
import component


ready = False

preview = fc.Camera(
    expand=True,
    preview_enabled=True,
)

camera_capture = ft.Image(
    src="",
    visible = False,
    fit = ft.BoxFit.CONTAIN,
    expand=True,
)



def build_camera_view():
    image_dir = component.get_image_path()
    os.makedirs(image_dir, exist_ok=True)

    state = {"data": None}

    
    # async def get_picture_info(e):
        
    # async def retake_picture(e):
    #     await preview.resume_preview()
    #     component.page.update()


    # async def save_picture(e):
    #     await preview.save_picture(camera_capture.src)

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

    
    return view 


async def init_camera(e=None):
    global ready

    ph = fph.PermissionHandler()
    component.page.services.append(ph)
    if await ph.request(fph.Permission.CAMERA) != fph.PermissionStatus.GRANTED:
        print("camera access not granted")
        return
    
    cameras = await preview.get_available_cameras()

    if not cameras:
        print("no camera available")
        component.page.update()
        return

    await preview.initialize(
        description=cameras[0],
        resolution_preset= fc.ResolutionPreset.MEDIUM,
        enable_audio=False,
        image_format_group= fc.ImageFormatGroup.JPEG
    )

    ready = True


async def dispose_camera(e=None):
    await preview.pause_preview()
    component.camera_navbar.on_click = component.get_nav("camera")



async def capture_picture(e=None):
    global ready

    if not ready:
        print("camera not ready yet")
        
        return

    try:
        ready = False
        photo = await preview.take_picture()
        camera_capture.src = photo
        print("Photo Taken!!!")
        await preview.pause_preview()
    except Exception as e:
        print("ERRORR !!",e)
    finally:
        ready = True
    
    component.page.update()




def build_camera_navbar():

    camera_navbar = component.get_camera_navbar()
    camera_navbar.on_click = capture_picture

    return ft.Container(
        bgcolor="#ffffff",
        
        height=70,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_AROUND,
            controls=[
                component.get_wildex_navbar(),
                camera_navbar,
                component.get_journal_navbar(),
            
            ]
        )
    )