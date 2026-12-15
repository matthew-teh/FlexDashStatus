import reflex as rx
from reflex.style import set_color_mode, color_mode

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
                on_click=set_color_mode(rx.cond(color_mode == "dark", "light", "dark"))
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
        border_radius="8px",
        border=b,
        height="94vh",
        width="60%"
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
    )

style = {
    "font_family": "Google Sans Flex"
}

app = rx.App(
    style = style,
    stylesheets = [
        "https://fonts.googleapis.com/css2?family=Google+Sans+Flex:opsz,wght@1..144,1..1000&display=swap"
    ]
)