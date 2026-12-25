from DB import wild_by_id
from pages.wildex import build_wildex_view
from pages.detailview import build_detail_view
from pages.journal import build_journal_view
from pages.camera import build_camera_view
from pages.camera_result import build_camera_result

import component



home = {
    "home": any,
    "home_key": "",
}
key = "wildex"

def refresh_page(e=None):
    global home, key
    print("refresh, route =", component.page.route)

    page = component.page
    # component.page.views.clear()


    if page.route.startswith("/Journal"):
        key = "journal"
    elif page.route.startswith("/Wildex"):
        key = "wildex"
    elif page.route.startswith("/Camera"):
        key = "camera"

    if home is None or home["home_key"] != key:
        if key == "wildex":
            home["home"] = build_wildex_view()
        elif key == "journal":
            home["home"] = build_journal_view()


        home["home_key"] = key

    if not page.views or page.views[0] is not home:
        page.views.clear()
        page.views.append(home["home"])

    del page.views[1:]

    result = component.extract_data(page.route)

    if page.route.startswith("/Wildex"):

        if result is not None:
            region, wid = result
            wild = wild_by_id(region, wid)

            if wild:
                print(result)
                component.page.views.append(build_detail_view([region, wild]))

    # elif page.route.startswith("/Journal"):

    #     component.page.views.append(build_journal_view())

    elif page.route.startswith("/Camera"):

        
        print("this is the result ",result)

        if result is not None:
            dwa, id = result
            component.page.views.append(build_camera_result(component.temp_image))
            return

        component.page.views.clear() 
        view, init = build_camera_view()
        component.page.views.append(view)
        component.page.run_task(init)
        

    component.page.update()


async def view_pop(e):
    print("view_pop, view =", e.view.route if e.view else None)

    if e.view is not None:
        component.page.views.remove(e.view)

        await component.page.push_route(
            component.page.views[-1].route
        )