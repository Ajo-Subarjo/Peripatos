import flet as ft
import component


def build_detail_view(data):
        region_name = data[0]
        wild = data[1]
        # print(f"/wild/{region_name}/{wild['id']}")




        def info_row(label, label_value):
            return ft.Row(
                spacing=0,
                controls=[
                    ft.Text(label,width=164, size=16, color="#483B46"),
                    ft.Text(f":  {label_value}", size=16, weight=ft.FontWeight.BOLD, color="#483B46"),
                ]
            )


        location = ft.Container(
            padding=12,
            border_radius=ft.BorderRadius.only(top_left=12,top_right=12),
            bgcolor="#c5dad4",
            content= ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_AROUND,
                controls=[
                    ft.Text(
                        f"{wild["Country"]}/{wild["Province"]}/{wild["City"]}",
                        color="#483B46",
                        weight=ft.FontWeight.W_500,
                        size=14
                    ),
                    ft.Text(
                        f"{wild["Coordinate"]}",
                        weight=ft.FontWeight.W_500,
                        color="#483B46",
                        size=14
                    ),
                    ft.Text(
                        # f"{wild["id"]}",
                        "2026-12-22-14.05",
                        weight=ft.FontWeight.W_500,
                        color="#483B46",
                        size=14
                    )
                ]
            )
        )
        
        details = ft.Column(
            controls=[
                ft.Text(
                    "Details",
                    weight=ft.FontWeight.BOLD,
                    size=24,
                    color="#483B46"
                ),
                ft.Container(
                    padding=16,
                    content=ft.Column(
                        controls=[
                            info_row("Scientific Name", wild["ScientificName"]),
                            info_row("Species", wild["Species"]),
                            info_row("Genus", wild["Genus"]),
                            info_row("Family", wild["Family"]),
                        ]
                    ),
                ),                                                  
            ]
        )
        description = ft.Column(
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(
                            "Description",
                            weight=ft.FontWeight.BOLD,
                            size=24,
                            color="#483B46"
                        ),
                        ft.Container(
                            bgcolor="#c5dad4",
                            padding=ft.Padding.only(top=6,bottom=6,left=12,right=12),
                            border_radius=12,
                            content=ft.Text(
                                f"Confidence Skor  : {wild['ConfidenceScore']}",
                                color="#483B46",
                                weight=ft.FontWeight.W_500
                            ),
                        ),
                    ]
                ),
                ft.Container(
                    padding=12,
                    expand=True,
                    height=172,
                    content=ft.Column(
                        scroll=ft.ScrollMode.AUTO,
                        controls=[
                            ft.Text(
                                wild["Description"],
                                text_align=ft.TextAlign.JUSTIFY,
                                size=16,
                                color="#483B46",
                            ),
                        ]
                    ),
                ),
            ]
        )
        return ft.View(
            appbar=ft.AppBar(title=ft.Text(wild['CommonName']),bgcolor="#356859"),
            padding=0,
            bgcolor="#e8eeed",
            controls=[
                ft.SafeArea(
                    expand=True,
                    content=ft.Hero(
                        tag=component.card_tag(region_name,wild['id']),
                        transition_on_user_gestures=True,
                        expand=True,
                        content=ft.Column(
                            expand=True,
                            horizontal_alignment=ft.CrossAxisAlignment.START,                                    
                            controls=[
                                component.build_wild_image(region_name, wild['id'], 450, 220),
                                ft.Container(
                                    expand=True,
                                    padding=ft.Padding.only(left=10,right=10),
                                    content=ft.Column(
                                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                        controls= [
                                            description,
                                            details,
                                            location,
                                        ]
                                    )
                                )
                            ],
                        )
                    )
                )
            ]
        )
                                    

        