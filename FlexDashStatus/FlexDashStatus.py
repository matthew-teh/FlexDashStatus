import reflex as rx
from .FDbackend import Status, Admin
from reflex.style import set_color_mode, color_mode, resolved_color_mode

def header() -> rx.Component:
    b = rx.cond(
        color_mode == "dark",
        "1px solid rgba(255, 255, 255, 0.1)",
        "1px solid rgba(0, 0, 0, 0.1)",
    )
    return rx.box(
        rx.hstack(
            rx.heading("Flex"),
            rx.image("/logo.svg", height="100%", width="auto", border = b,border_radius="8px"),
            rx.heading("ash Status"),
            rx.spacer(),
            rx.icon(
                rx.cond(color_mode == "dark", "sun", "moon"),
                cursor="pointer",
                on_click=[set_color_mode(rx.cond(color_mode == "dark", "light", "dark")), Status.set_light(resolved_color_mode)], 
            ),
            spacing="1",
            align="center",
            height="100%",
            
        ),
        border_bottom=b,
        margin_bottom="1vh",
        padding="8px",
        height="5vh",
        width="60%",
    )

def gridboxes(domain, data) -> rx.Component:
    d = domain.split("_")[0]
    data_processed = data[Status.settings["data_showing_grid"][0] : Status.settings["data_showing_grid"][1]]
    c = rx.cond(
        data[0]["status"] == "UP",
        rx.color_mode_cond(light = "#16A34A", dark = "#22C55E"),
        rx.color_mode_cond(light = "#DC2626", dark = "#EF4444")
    )
    g_id = f"gradient_{domain.split("_")[1].replace(" ", "_")}g"
    return rx.vstack(
        rx.hstack(
            rx.box(width="20px", height="20px", border_radius="8px", background_color=c),
            rx.text(d, font_size="16px"),
            rx.spacer(),
            rx.text(f"{data[-1]["ms"]}ms", font_size="13px", opacity=0.75),
            rx.text(),
            align="center",
            spacing="2",
            padding="8px",
            width="100%",
        ),
        rx.vstack(
            rx.recharts.area_chart(
                rx.el.svg.defs(
                    rx.el.svg.linear_gradient(
                        rx.el.svg.stop(
                            offset="5%", stop_color = c, stop_opacity=0.8
                        ),
                        rx.el.svg.stop(
                            offset="95%", stop_color = c, stop_opacity=0.2
                        ),
                        id = g_id,
                        x1 = 0, x2 = 0, y1 = 0, y2 = 1,
                    ),
                ),
                rx.recharts.area(
                    data_key = "ms",
                    stroke = f"{c}50",
                    fill = f"url(#{g_id})",
                    type_ = "natural",
                ),
                rx.recharts.y_axis(domain=[0, "auto"], hide=True),
                rx.recharts.graphing_tooltip(),
                margin= {"top": 20, "right": 0, "bottom":0, "left": 0},
                wrapper_style = {"backgroundColor": c},
                data = data_processed,    
                height="100%"
            ),
            min_height="0",
            flex="1",
            width="100%",
        ), 
        spacing="0",
        background_color=f"{c}10",
        height="100%",
        width="100%",
        aspect_ratio="1/1",
        border_radius="8px",
    )

def rowsboxes(domain, data) -> rx.Component:
    b = rx.color_mode_cond(
        light = "1px solid rgba(0, 0, 0, 0.1)",
        dark  = "1px solid rgba(255, 255, 255, 0.1)"
    )
    d = domain.split("_")[0]
    c = rx.cond(
        data[0]["status"] == "UP",
        rx.color_mode_cond(light = "#16A34A", dark = "#22C55E"),
        rx.color_mode_cond(light = "#DC2626", dark = "#EF4444")
    )
    r_id = f"gradient_{domain.split("_")[1].replace(" ", "_")}h"
    data_processed = data[Status.settings["data_showing_rows"][0] : Status.settings["data_showing_rows"][1]]
    return rx.hstack(
        rx.hstack(
            rx.box(background_color= c, width="16px",height="100%", border_radius="8px"),
            rx.text(d), 
            width="14%",
            height="100%",
            align="center"
        ),
        rx.hstack(
            rx.separator(width="1px", height="80%"),
            rx.spacer(),
            rx.text(f"{data[-1]["ms"]}ms", opacity=0.8),
            rx.spacer(),
            rx.separator(width="1px", height="80%"),
            width="10%",
            height="100%",
            align="center",
        ),
        rx.hstack(
            rx.recharts.area_chart(
                rx.el.svg.defs(
                    rx.el.svg.linear_gradient(
                        rx.el.svg.stop(offset="5%", stop_color= c, stop_opacity=0.2),
                        rx.el.svg.stop(offset="95%", stop_color= c, stop_opacity=0.8),
                        id = r_id,
                        x1 = 0, x2 = 0, y1= 0, y2= 1
                    ),
                 
                ),
                rx.recharts.area(
                    data_key = "ms",
                    stroke = f"{c}50",
                    fill = f"url(#{r_id})",
                    type_ = "natural",
                ),
                rx.recharts.y_axis(domain=[0, "5000"], hide=True),
                rx.recharts.graphing_tooltip(),
                margin = {"top": 5, "right": 0, "bottom" : 0, "left": 0},
                wrapper_style = {"backgroundColor": c},
                data = data_processed,
                height="100%",
            ),
            
            flex="1",
            height="100%",

        ),
        spacing="2",
        align="center",
        padding="8px",
        border = b,
        width="100%",
        height="60px",
        border_radius="8px",
        background_color=f"{c}08",
    )

def top_bar() -> rx.Component:
    b = rx.cond(
        color_mode == "dark",
        "1px solid rgba(255, 255, 255, 0.1)",
        "1px solid rgba(0, 0, 0, 0.1)",
    )
    return rx.hstack(
        rx.hstack(
            rx.box(
                height="56px", 
                width="20px", 
                border_radius="8px", 
                background_color=Status.status["light"]
            ),
            rx.vstack(
                rx.text(Status.status["desc"], font_size="24px"),
                rx.text(Status.status["desc1"], font_sizde="16px", opacity=0.8),
                spacing="0"
            ),
            background_color=f"{Status.status["light"]}15",
            align="center",
            border_radius="8px 0px 8px 8px",
            padding="8px",
            spacing="2",
            flex="1",

        ),
        rx.vstack(
            rx.hstack(
                rx.box(
                    background_color = f"{Status.status["light"]}15", 
                    height="100%", 
                    flex="1",
                    border_radius="0px 8px 8px 0px"
                ),
                rx.dialog.root(
                    rx.dialog.trigger(
                        rx.vstack(
                            rx.icon("Settings", opacity=0.75),
                            width="60px", height="32px", 
                            background_color="var(--gray-2)",
                            _hover={"background_color": "var(--gray-4)"},
                            align="center", justify="center",
                            border_radius="8px",
                            
                            ),
                        ),
                    rx.dialog.content(
                        rx.vstack(
                            rx.hstack(
                                rx.text("Edit Settings", font_size="24px"),
                                rx.dialog.close(rx.icon("x", opacity=0.75, _hover={"opacity": 1})),
                                align="center",
                                justify="between", 
                                width="100%",
                            ),
                            rx.hstack(
                                rx.vstack(
                                    rx.text("Grids Only", font_size="16px", padding_left="8px"),
                                    rx.vstack(
                                        rx.text("Cards per row"),
                                        rx.segmented_control.root(
                                            rx.foreach(
                                                ["1", "2", "3", "4", "5", "6"],
                                                lambda item: rx.segmented_control.item(item, value=item),
                                            ),
                                            on_change = Status.change_grids,
                                            value = Status.settings["cards_per_row"],
                                            width = "100%",
                                        ),
                                        padding="8px",
                                        border=b,
                                        border_radius="8px",
                                        width="100%",   
                                    ),
                                    rx.vstack(
                                        rx.text(f"Number of data points: {Status.settings["data_showing_grid"]}"),
                                        rx.hstack(
                                            rx.text("0"),
                                            rx.hstack(rx.slider(
                                                default_value = Status.settings["data_showing_grid"],
                                                min = 0,
                                                max = Status.max_data_points,
                                                size="1",
                                                width="100%",
                                                surface="soft",
                                                on_change = Status.set_dp_grid,

                                            ),flex="1"),
                                            rx.text("100"),
                                            width="100%",
                                            spacing="2",
                                            align="center",
                                        ),
                                        padding="8px",
                                        border=b,
                                        border_radius="8px",
                                        width="100%"
                                    ),
                                    spacing="2",
                                    width="50%",
                                    overflow = "hidden"
                                ),
                                rx.separator(width="1px", height="100%", orientation="vertical"),
                                rx.vstack(
                                    rx.text("Rows only", font_size="16px", padding_left="8px"),
                                    rx.vstack(
                                        rx.text(f"Number of data points: {Status.settings["data_showing_rows"]}"),
                                        rx.hstack(
                                            rx.text("0"),
                                            rx.hstack(rx.slider(
                                                default_value = Status.settings["data_showing_rows"],
                                                min = 0, 
                                                max = Status.max_data_points,
                                                size="1",
                                                width="100%",
                                                surface="soft",
                                                on_change = Status.set_dp_rows,
                                            ), flex="1"),
                                            rx.text("100"),
                                            width="100%",
                                            align="center",
                                            spacing="2",
                                        ),
        
                                        padding="8px", border=b, border_radius="8px", width="100%"
                                    ),
                                    width="50%",
                                ),
                                height="100%",
                                width="100%",
                            ),
                            height="100%",
                            width="100%",             
                        ),
                        width="50vw",
                        max_width="100vw",
                        height="80vh",
                    ),
                ),
                width="100%",
                height="calc(50% - 4px)",
                spacing="2",
            ),
            rx.box(
                rx.box(
                    rx.segmented_control.root(
                        rx.segmented_control.item(rx.icon("layout-grid", opacity=0.75), value="grid", height="32px"),
                        rx.segmented_control.item(rx.icon("rows-3", opacity=0.75), value="rows", height="32px"),
                        width="120px",
                        height="32px",
                        value = Status.settings["type"],
                        on_change= lambda: Status.change_type
                    ),
                    padding = "8px 0px 0px 8px",
                    border_radius="8px 0px 0px 0px",
                    background_color="var(--gray-1)",
                    height="100%",
                ),
                height="calc(50% + 4px)",
                background_color=f"{Status.status["light"]}15",
            ),
            background_color="var(--gray-1)",
            border_radius="0px",
            spacing="0",
            height="100%",
        ),
        width="100%",
        spacing="0",
        height="76px",
    ) # Making dual mode, grid and rows. Use Icon : layout-grid, rows-3

def body() -> rx.Component:
    b = rx.cond(
        color_mode == "dark",
        "1px solid rgba(255, 255, 255, 0.1)",
        "1px solid rgba(0, 0, 0, 0.1)",
    )
    x = Status.domain[1]["data"].length() #type:ignore
    return rx.box(
        rx.vstack(
            top_bar(),
            rx.vstack(
                rx.text(f"FlexDash APPS, showing last {x} pings, interval 1 minute, timeout 5000ms", opacity=0.8),
                rx.cond(
                    Status.settings["type"] == "grid",
                    rx.grid(
                        rx.foreach(
                            Status.domain,
                            lambda item: gridboxes(item["domain"], item["data"])
                        ),
                        width="100%",
                        gap = "8px",
                        columns = Status.settings["cards_per_row"],
                    ),
                    rx.vstack(
                        rx.foreach(
                            Status.domain,
                            lambda item: rowsboxes(item["domain"], item["data"])
                        ),
                        width="100%",
                        spacing="2"
                    ),
                ),
                width="100%",
            ),
            rx.vstack(
                rx.text(f"Services, showing last {x} pings, interval 1 minute, timeout 5000ms", opacity=0.8),
                rx.cond(
                    Status.settings["type"] == "grid",
                    rx.grid(
                        rx.foreach(
                            Status.domain1,
                            lambda item: gridboxes(item["domain"], item["data"])
                        ),
                        width="100%",
                        gap = "8px",
                        columns = Status.settings["cards_per_row"],
                    ),
                    rx.vstack(
                        rx.foreach(
                            Status.domain1,
                            lambda item: rowsboxes(item["domain"], item["data"])
                        ),
                        width="100%",
                        spacing="2"
                    ),
                ),
                width="100%",
            ),
            padding="8px",
            border_radius="8px",
            border=b,
            height="100%",
            width="100%",
            spacing="2",
            ),
        width="60%",
        flex="1"
    )

def footer() -> rx.Component:
    b = rx.cond(
        color_mode == "dark",
        "1px solid rgba(255, 255, 255, 0.1)",
        "1px solid rgba(0, 0, 0, 0.1)",
    )
    return rx.box(
        rx.hstack(
            rx.text("FlexDash Status, 2026", weight="bold"),
            
            rx.spacer(),
            rx.hstack(
                rx.text("Available on", weight="bold"),
                rx.image(
                    src="/lockup-github-16.svg",
                    filter=rx.cond(color_mode=="dark", "invert(100%)", ""),
                ),
                align="center",
                cursor="pointer",
                opacity=1,
                _hover={"opacity": 0.5},
                transition="all 0.2s ease",
                on_click=rx.redirect("https://github.com/matthew-teh/FlexDashStatus", is_external=True)
            ),
            spacing="1",
            align="center",
            height="100%",
            width="100%",
        ),
        border_top = b,
        width="60%",    
        height="5vh",
        padding="8px",
        margin_top = "1vh",
    )
@rx.page("/", title="FlexDash | Status", on_load=[Status.read_from_cloud, Status.load_status])
def status() -> rx.Component:
    return rx.scroll_area(
        rx.vstack(
            header(),
            body(),
            footer(),
            align="center",
            height="100%",
            width="100%",
            spacing="0"
        ),
        height="100vh",
        width="100vw",
        type="scroll",
        on_mount=Status.set_light(resolved_color_mode)
    )

@rx.page("/admin", "FlexDash Status | Admin")
def admin() -> rx.Component:
    return rx.vstack(
        header(),

        rx.box(
            rx.cond(
                Admin.authenticated,
                rx.vstack(
                    rx.heading("FlexDash Status Admin Panel"),
                    rx.text("Edit Status page."),
                    rx.card(
                        rx.vstack(
                            rx.text("Mode"),
                            rx.segmented_control.root(
                                rx.segmented_control.item("manual", value="manual"),
                                rx.segmented_control.item("maintain", value = "maintain"),
                                value= Admin.status["mode"],
                                on_change=lambda: Admin.change_mode
                            ),
                            rx.text("Light"),
                            rx.segmented_control.root(
                                rx.segmented_control.item("green", value= "GREEN"),
                                rx.segmented_control.item("yellow", value= "YELLOW"),
                                rx.segmented_control.item("red", value= "RED"),
                                value= Admin.status["status"],
                                on_change= lambda: Admin.change_status
                            ),
                            rx.text("Description 0"),
                            rx.input(
                                placeholder = Admin.status["desc"],
                                width="100%",
                                disabled = rx.cond(Admin.status["mode"] == "maintain", True, False),
                                value= Admin.desc0,
                                on_change= Admin.cdesc0
                            ),
                            rx.text("Description 1"),
                            rx.input(
                                placeholder = Admin.status["desc1"],
                                width="100%",
                                disabled = rx.cond(Admin.status["mode"] == "maintain", True, False),
                                value= Admin.desc1,
                                on_change= Admin.cdesc1
                            ),
                            width="100%",
                        ),
                        width="100%"
                    ),
                    rx.hstack(
                        rx.button("SAVE & EXIT", on_click = lambda: Admin.save),
                        width="100%",
                        align="center",
                        justify="end",
                    ),
                    padding="8px",
                ),
                rx.vstack(
                    rx.card(
                        rx.vstack(
                            rx.text("Authenticate to FlexDash Status Editing"),
                            rx.text("Password"),
                            rx.hstack(
                                rx.input(placeholder="********", type="password", flex="1", value=Admin.pswd, on_change=Admin.pswd_change),
                                rx.button("Enter", on_click=Admin.pswd_verify),
                                width="100%"
                            ),
                        ),
                    ),
                    align="center", justify="center",
                    height="100%",
                    width="100%"
                ),
            ),
            height="94vh",
            width="60%",
            border= rx.cond(
                color_mode == "dark",
                "1px solid rgba(255, 255, 255, 0.1)",
                "1px solid rgba(0, 0, 0, 0.1)",
            ),
            border_radius="8px",
        ),
    
        footer(),
        spacing="1",
        height="100vh",
        width="100vw",
        align="center",
    )
style = {
    "font_family": "Google Sans Flex"
}

app = rx.App(
    style = style, # type: ignore
    stylesheets = [
        "https://fonts.googleapis.com/css2?family=Google+Sans+Flex:opsz,wght@1..144,1..1000&display=swap"
    ]
)

