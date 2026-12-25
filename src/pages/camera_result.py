import math
import os
from PIL import Image
from io import BytesIO
from datetime import datetime
import router
import flet as ft
import component
import ai_core
import DB




def build_camera_result(data):
    image_dir = component.get_image_path()
    os.makedirs(image_dir, exist_ok=True)


    journal = ft.Container(
        disabled=True, #for netxt update added journal
        border=ft.Border.all(2, "#c5dad4"),
        border_radius=5,
        width=48,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Image(
                    src="",#'icon/journal_icon.svg',
                    rotate= math.radians(90),
                    # color="#356859",
                    width=48,
                    height=48,
                )
            ]
        ),
        # on_click=get_nav("journal")   
    )

    retake_camera = ft.Container(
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
        # on_click=capture_picture
    )


    async def animal():
        wildex.disabled = True
        wildex.update()
        status.visible = True
        status.update()
        print("processingg !!!!!")
        id = datetime.now().strftime("%Y%m%d%H%M%S")
        path = f"{image_dir}/{id}.jpg"
        with Image.open(BytesIO(component.temp_image)) as img:
            img.rotate(
                90,
                expand=True
            )
            output = BytesIO()
            img.save(output,format='JPEG')
        with open(path,'wb') as image:
            image.write(output.getvalue())
        result = await ai_core.identify_animal(output.getvalue())
        print(result)

        # print(type(result))
        DB.save_to_db(
            id=int(id),
            result=result,
            # Coordinate="312313123, 123123123123",
            # City="Bandung",
            Province="Wild",
            # Country="Indonesia"
        )
        component.get_nav("wildex")(None)
        component.page.update()
    




    def set_wildex_popup():
        wildex_popup.visible = not wildex_popup.visible

    wildex = ft.Container(
        border=ft.Border.all(2, "#c5dad4"),
        border_radius=5,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Image(
                    src='icon/image_icon.svg',
                    rotate= math.radians(90),
                    # color="#356859",
                    width=48,
                    height=48,
                )
            ]
        ),
        on_click= animal#set_wildex_popup 
    )

    def popup_item(name,icon_path,function):
        return ft.Container(
            # border=ft.Border.all(2, "#c5dad4"),
            border_radius=5,
            bgcolor="#c5dad4",
            # padding=ft.Padding.only(left=12,right=12),
            width=124,
            content=ft.Row(
                tight=True,
                alignment=ft.MainAxisAlignment.CENTER,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Text(
                        name,
                        color="#356859",
                        weight=ft.FontWeight.BOLD
                    ),
                    ft.Image(
                        src=icon_path,
                        # rotate= math.radians(90),
                        # color="#356859",
                        width=48,
                        height=48,
                    ),
                ]
            ),
            on_click= function
        )

    status = ft.Container(
        visible=False,
        content=ft.Text(
            "Loading",
            size=65
        )
    )


    wildex_popup = ft.Container(
        rotate= math.radians(90),
        border_radius=ft.BorderRadius.only(top_left=12,bottom_left=12),
        visible=False,
        padding=12,
        bgcolor="#ffffff",
        bottom=0,
        offset=ft.Offset(0,0.01),
        content=ft.Column(
            wrap=True,
            tight=True,
            controls=[
                popup_item("PLANT","icon/image_icon.svg",""),
                popup_item("ANIMAL","icon/image_icon.svg",animal),
            ]
        ),
    )

    return ft.View(
        appbar=ft.AppBar(title=ft.Text("camera result"),bgcolor="#356859"),
        padding=0,
        bgcolor="#262828",
        controls=[
            ft.Stack(
                expand=True,
                controls=[
                    ft.Image(
                        src=component.temp_image,
                        scale=ft.Scale(scale_y=1.06),
                    ),
                    wildex_popup
                ]
            ),
            status,    
            ft.Container(
                alignment=ft.Alignment.CENTER_LEFT,
                bgcolor="#ffffff",
                height=90,
                padding=ft.Padding.only(left=24,right=24),
                content=ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_AROUND,
                    controls=[
                        wildex,
                        retake_camera,
                        journal
                    ]
                ),
            )
        ]
    )