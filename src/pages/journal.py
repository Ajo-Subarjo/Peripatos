import flet as ft
import component
from DB import get_journal


region_visible = []
region_sections = []
is_filter_list_open = False



def build_journal_view():
    component.page.views.clear()


    # filter_box = component.build_filter_box(get_grouped(), get_regions, on_filter_region_selected)

    region_sections.clear()



    cards = []

    for journal in get_journal():
        # print(journal)
        cards.append(build_card(journal))


    return ft.View(
        route="/Journal",
        appbar=ft.AppBar(
            title=ft.Text("Journal"),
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
                            controls=[
                                ft.GridView(
                                    expand=True,
                                    runs_count=3,
                                    max_extent=180,
                                    child_aspect_ratio=0.93,
                                    spacing=8,
                                    run_spacing=8,
                                    controls=cards
                                ),
                                # ft.Container(
                                #     width=150,
                                #     right=20,
                                #     bottom=20,
                                #     content=ft.Column(
                                #         horizontal_alignment=ft.CrossAxisAlignment.END,
                                #         spacing=-20,
                                #         controls=[
                                #             filter_box,
                                #             ft.FloatingActionButton(
                                #                 icon=ft.Icons.FILTER_LIST_ROUNDED,
                                #                 bgcolor="#ffffff"
                                #             )
                                #         ]
                                #     )
                                # )
                            ]
                        )
                    ),
                    component.build_navbar()
                ]
            )
        ]
    )



def build_card(journal):

    return ft.GestureDetector(
        mouse_cursor=ft.MouseCursor.CLICK,
        on_tap= component.get_nav("on_card_click", ["journal", journal['id']]),
        content=ft.Hero(
            tag=component.card_tag("journal", journal['id']),
            content=ft.Container(
                bgcolor="#e8eeed",
                padding=8,
                border_radius=5,
                shadow=ft.BoxShadow(
                    blur_radius=3,
                    spread_radius=2,
                    color="#afc2bc",
                    offset=ft.Offset(5,4),
                ),
                content=ft.Column(
                    spacing=1,
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Container(
                            alignment=ft.Alignment.CENTER,
                            # content=component.build_wild_image("west_java",'650', 130, 100),
                            content=component.build_journal_image(journal['id'], 130, 100)
                        ),
                        ft.Text(
                            journal['title'],
                            margin=ft.Margin.only(top=2),
                            max_lines=1,
                            size=16,
                            text_align=ft.TextAlign.CENTER,
                            weight=ft.FontWeight.BOLD,
                            overflow=ft.TextOverflow.ELLIPSIS,
                            color="#483B46",
                            no_wrap=True
                        )
                    ]
                )
            )
        )
    )




def on_filter_region_selected(e):
    region = e.control.data


    if region in region_visible:
        region_visible.remove(region)
    else:
        region_visible.append(region)

    e.control.bgcolor = "#356859" if region in region_visible else "#292929"

    for s in region_sections:
        if not region_visible or s.data in region_visible:
            s.visible = True
        else:
            s.visble = False

    component.page.update()