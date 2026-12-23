import flet as ft
import component
from DB import get_wild_grouped, get_wild_regions

region_visible = []
region_sections = []
is_filter_list_open = False

def build_wildex_view():

    component.page.views.clear()
    
    grouped = get_wild_grouped()


    filter_box = component.build_filter_box(
        get_wild_grouped(),
        get_wild_regions(),
        on_filter_region_selected
    )


    def toggle_filter():
        global is_filter_list_open
        is_filter_list_open = not is_filter_list_open
        # print(filter_box.visible)

        filter_box.opacity = 1 if is_filter_list_open else 0
        filter_box.scale =ft.Scale(scale=1 if is_filter_list_open else 0, alignment=ft.Alignment.BOTTOM_RIGHT)

        component.page.update()

    region_sections.clear()

    
    for region_name, wilds in grouped.items():
        
        cards = []


        for wild in wilds:
            cards.append(build_card(region_name, wild)) 


        region_sections.append(
            ft.Column(
                margin= ft.Margin(0,15,0,0),
                data=region_name,
                controls=[
                    ft.Text(
                        region_name.replace("_", " ").title(),
                        size=16,
                        color="#3E3A34",
                        weight=ft.FontWeight.BOLD,
                    ),
                    ft.GridView(
                        expand=True,
                        runs_count=3,
                        max_extent=180,
                        child_aspect_ratio=0.93,
                        spacing=8,
                        run_spacing=8,
                        controls= cards,
                    ),
                ],
                spacing=10
            )
        )

        
    return ft.View(
        route="/Wildex",
        appbar=ft.AppBar(
            title=ft.Text("WILDEX"),
            bgcolor="#356859",
            color="#e1eeee",
        ),

        bgcolor="#c5dad4",

        padding=0,
        controls=[
            ft.Column(
                expand=True,
                controls=[
                    ft.SafeArea(
                        expand=True,
                        minimum_padding=10,
                        content=ft.Stack(
                            expand=True,
                            controls= [
                                ft.ListView(
                                    expand=True,
                                    spacing=4,
                                    controls=region_sections
                                ),
                                ft.Container(
                                    width=150,
                                    right=20,
                                    bottom=20,
                                    content=ft.Column(
                                        horizontal_alignment=ft.CrossAxisAlignment.END,
                                        spacing=-20,
                                        controls= [
                                            filter_box,
                                            ft.FloatingActionButton(
                                                icon=ft.Icons.FILTER_LIST_ROUNDED,
                                                bgcolor= "#ffffff",
                                                # offset=ft.Offset(0,-0.5),
                                                on_click=toggle_filter
                                            )
                                        ]
                                    ),
                                ),
                            ]   
                        )
                    ),
                    component.build_navbar(),
                ]
            ),
        ],
    )



def build_card(region_name, wild):
    print(region_name)
    return ft.GestureDetector(
        mouse_cursor=ft.MouseCursor.CLICK,
        
        on_tap= component.get_nav("on_card_click", ["Wildex",region_name, wild['id']]),
        content= ft.Hero(
            tag=component.card_tag(region_name, wild['id']),
            transition_on_user_gestures=True,
            content=ft.Container(
                bgcolor="#e8eeed",
                # border=ft.Border.all(2, "#A0E4E5"),
                padding=8,
                border_radius=5,
                shadow=ft.BoxShadow(
                    blur_radius=3,
                    spread_radius=2,
                    color="#afc2bc",
                    offset=ft.Offset(5, 4),
                ),
                content=ft.Column(
                    spacing=1,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            alignment=ft.Alignment.CENTER,
                            content=component.build_wild_image(region_name,wild['id'], 130, 100)
                        ),                        
                        ft.Text(
                            f"{wild['CommonName']}",
                            margin=ft.Margin.only(top=2),
                            size=16,
                            text_align=ft.TextAlign.CENTER,
                            weight=ft.FontWeight.BOLD,
                            overflow=ft.TextOverflow.ELLIPSIS,
                            color="#483B46",
                            no_wrap=True,
                        ),
                    ]
                )
            )
        )
    )

def on_filter_region_selected(e):
    region = e.control.data
    # print(is_selected)

    if region in region_visible:
        region_visible.remove(region)
    else:
        region_visible.append(region)

    e.control.bgcolor = "#356859" if region in region_visible else "#292929"
    
    # print(region_visible)
    for s in region_sections:
        if not region_visible or s.data in region_visible:
            s.visible = True
        else:
            s.visible = False

    component.page.update()