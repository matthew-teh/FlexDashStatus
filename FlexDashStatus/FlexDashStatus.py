import reflex as rx
from .FDbackend import Status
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

def body() -> rx.Component:
    b = rx.cond(
        color_mode == "dark",
        "1px solid rgba(255, 255, 255, 0.1)",
        "1px solid rgba(0, 0, 0, 0.1)",
    )
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.hstack(
                    rx.box(height="56px", width="20px", border_radius="8px", background_color=Status.status["light"]), # type: ignore
                    rx.vstack(
                        rx.text(Status.status["desc"], font_size="24px"),
                        rx.text(Status.status["desc1"], font_sizde="16px", opacity=0.8),
                        spacing="1"
                    ),
                    background_color=f"{Status.status["light"]}15",
                    align="center",
                    border_radius="8px 0px 8px 8px",
                    padding="8px",
                    spacing="2",
                    flex="1",
                ),
                rx.vstack(
                    rx.box(flex="1", width="100%", background_color=f"{Status.status["light"]}15", border_radius="0px 8px 8px 0px"),
                    rx.box(
                        rx.box(
                            rx.segmented_control.root(
                                rx.segmented_control.item(rx.icon("layout-grid", opacity=0.9, size=20), value="grid"),
                                rx.segmented_control.item(rx.icon("rows-3", opacity=0.9, size=20), value="rows"),
                            
                                value = Status.style,
                                on_change = lambda: Status.change_style,
                            ),
                            border_radius="8px 0px 8px 0px",
                            padding_left="8px",
                            padding_top="8px",
                            background_color="var(--gray-1)",
                        ),
                        background_color=f"{Status.status["light"]}15",
                        border_radius="0px 0px 8px 0px",
                    ),
                    spacing="0",
                    align="end",
                    justify="end",
                    height="100%",
                ),
                width="100%",
                spacing="0"
            ), # Making dual mode, grid and rows. Use Icon : layout-grid, rows-3

            rx.cond(
                Status.style == "grid",
                rx.box(

                    height="100%",
                    width="100%",
                ),
                rx.box(
                    height="100%",
                    width="100%",
                ),
            ),
            padding="8px",
            border_radius="8px",
            border=b,
            height="100%",
            width="100%"
            ),
        width="60%",
        height="89vh"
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
                transition="all 0.2s ease"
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
@rx.page("/", title="FlexDash | Status")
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

style = {
    "font_family": "Google Sans Flex"
}

app = rx.App(
    style = style, # type: ignore
    stylesheets = [
        "https://fonts.googleapis.com/css2?family=Google+Sans+Flex:opsz,wght@1..144,1..1000&display=swap"
    ]
)