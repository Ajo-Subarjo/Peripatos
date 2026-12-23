import math
import os
from datetime import datetime
import flet as ft
import component
import ai_core
import DB




def build_camera_result(data):
    image_dir = component.get_image_path()
    os.makedirs(image_dir, exist_ok=True)


    journal = ft.Container(
        border=ft.Border.all(2, "#c5dad4"),
        border_radius=5,
        width=48,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Image(
                    src='icon/journal_icon.svg',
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
        on_click= set_wildex_popup 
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


    async def animal():
        print("processingg !!!!!")
        id = datetime.now().strftime("%Y%m%d%H%M%S")
        path = f"{image_dir}/{id}.jpg"
        with open(path, "wb") as f:
            f.write(component.temp_image)
        result = await ai_core.identify_animal(component.temp_image)
        print(result)

        # print(type(result))
        DB.save_to_db(
            id=int(id),
            result=result,
            Coordinate="312313123, 123123123123",
            City="Bandung",
            Province="West-Java",
            Country="Indonesia"
        )
        component.page.update()
        component.get_nav("on_card_click",["Wildex","West-Java",int(id)])(None)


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