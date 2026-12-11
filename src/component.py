import flet as ft


page: ft.Page


def card_tag(name, id):
    return f"card-{name}-{id}"


def build_wild_image(region_name, wild_id, sizeX, sizeY = None):

    if sizeY == None:
        sizeY = sizeX


    return ft.Container(
        content= ft.Container(
            width=sizeX,
            height=sizeY,
            alignment=ft.Alignment.CENTER,
            border_radius=0,
            content=ft.Image(
                src=(f"wild_image/{region_name}/{wild_id}.jpg"),
                gapless_playback=True,
                width=sizeX,
                height=sizeY,
                fit=ft.BoxFit.COVER
            ),
        )
    )


def build_journal_image(journal_id, sizeX, sizeY = None):
       
    if sizeY == None:
        sizeY = sizeX


    return ft.Container(
        content= ft.Container(
            width=sizeX,
            height=sizeY,
            alignment=ft.Alignment.CENTER,
            border_radius=0,
            content=ft.Image(
                src=(f"journal_image/{journal_id}.jpg"),
                gapless_playback=True,
                width=sizeX,
                height=sizeY,
                fit=ft.BoxFit.COVER
            ),
        )
    )



def build_filter_box(group, regions, function):
    return ft.Container(
        padding=8,

        border_radius=8,
        bgcolor="#ffffff",

        opacity=0,
        scale=0,
        animate_opacity=ft.Animation(200, ft.AnimationCurve.EASE_IN_OUT_SINE),
        animate_scale=ft.Animation(250, ft.AnimationCurve.EASE_IN_OUT_SINE),

        content=ft.Column(
            tight=True,
            height=min(len(group) * 50, 150),
            margin=ft.Margin(0,0,0,20),
            # scroll=ft.ScrollMode.AUTO,
            controls=[
                build_region_list_filter_button(regions, function),
            ]
        )
    )



def build_region_list_filter_button(regions,function):

    menu_items = []

    for region in regions:

        menu_items.append(
            ft.Container(
                content = ft.Text(region.replace("_", " ").title()),
                data=region,
                bgcolor= "#292929",
                border_radius=8,
                padding=12,
                on_click=function
            )
        )

    return ft.ListView(
        controls=menu_items,
        spacing=5,
        auto_scroll=False,
        expand=True
    )



def extract_data(route):
        parts = route.strip("/").split("/") 

        if len(parts) == 3 and parts[0] == "Wildex":
            try:
                return [parts[1], int(parts[2])]
            except ValueError:
                pass
        return None



def get_nav(name, data = []):

        if name == "on_card_click":
            def on_card_click(e):
                page.run_task(open_card, data)
            
            return on_card_click

        elif name == "wildex":
            print("wildex")
            def go_back(e):
               page.navigate("/Wildex")

            return go_back

        elif name == "journal":
            def journal_page(e):
                page.navigate("/Journal")

            return journal_page

        elif name == "camera":
            def camera_page(e):
                page.navigate("/Camera")
            
            return camera_page

        else:
            print(f"ERROR unknown navigation name: {name}")




async def open_card(data):
    if data[0] == "Wildex":
        print(data[0])
        await page.push_route(f"/{data[0]}/{data[1]}/{data[2]}")
    elif data[1] == "Journal":
        await page.push_route(f"/{data[0]}/{data[1]}")

def build_navbar():

    return ft.Container(
        bgcolor="#ffffff",
        
        height=70,
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_AROUND,
            controls=[
                ft.Container(
                    border_radius=1,
                    content=ft.Row(
                        controls=[
                            ft.Image(
                                src='icon/image_icon.svg',
                                # color="#356859",
                                width=48,
                                height=48,
                            )
                        ]
                    ),
                    on_click= get_nav("wildex") 
                ),
                ft.Container(
                    width=102,
                    height=72,
                    alignment=ft.Alignment.TOP_CENTER,
                    border_radius=32,
                    offset=ft.Offset(0, -0.35),
                    bgcolor="#c5dad4",
                    content=ft.Image(
                        src='icon/camera_icon.svg',
                        # color="#356859",
                        width=128,
                        height=128,
                    ),
                    on_click=get_nav("camera")
                ),
                ft.Container(
                    border_radius=1,
                    content=ft.Row(
                        controls=[
                            ft.Image(
                                src='icon/journal_icon.svg',
                                # color="#356859",
                                width=64,
                                height=64,
                            )
                        ]
                    ),
                    on_click=get_nav("journal")         
                )
            ]
        )
    )


