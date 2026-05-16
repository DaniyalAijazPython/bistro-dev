"""Navigation bar component."""
import reflex as rx
from bistro_dev.styles import COLORS, FONTS, SPACE
from bistro_dev.state import AppState


def nav_link(label: str, href: str) -> rx.Component:
    return rx.link(
        label,
        href=href,
        color=COLORS["cream_dim"],
        text_decoration="none",
        font_size="0.82rem",
        letter_spacing="0.1em",
        text_transform="uppercase",
        font_family=FONTS["body"],
        font_weight="500",
        transition="color 0.2s ease",
        _hover={"color": COLORS["gold"]},
        on_click=AppState.close_menu,
    )


def logo() -> rx.Component:
    return rx.hstack(
        rx.text(
            "Bistro",
            font_family=FONTS["display"],
            font_size="1.5rem",
            font_weight="700",
            color=COLORS["cream"],
        ),
        rx.text(
            "Dev",
            font_family=FONTS["mono"],
            font_size="1.5rem",
            font_weight="700",
            color=COLORS["gold"],
        ),
        spacing="1",
        align="center",
    )


def mobile_menu() -> rx.Component:
    return rx.cond(
        AppState.menu_open,
        rx.vstack(
            nav_link("Restaurant", "#restaurant"),
            nav_link("Menu", "#menu"),
            nav_link("Reserve", "#reserve"),
            nav_link("Portfolio", "#portfolio"),
            nav_link("Contact", "#contact"),
            rx.button(
                "Reserve a Table",
                background=COLORS["gold"],
                color=COLORS["deep"],
                font_family=FONTS["body"],
                font_weight="600",
                font_size="0.85rem",
                letter_spacing="0.05em",
                padding=f"{SPACE['sm']} {SPACE['lg']}",
                border_radius="6px",
                border="none",
                cursor="pointer",
                _hover={"background": COLORS["gold_light"]},
            ),
            spacing="5",
            padding=f"{SPACE['xl']} {SPACE['xl']}",
            background=COLORS["surface"],
            border_top=f"1px solid {COLORS['surface_2']}",
            width="100%",
            align="start",
            display=["flex", "flex", "none"],
        ),
    )


def navbar() -> rx.Component:
    return rx.box(
        rx.box(
            rx.hstack(
                logo(),
                rx.hstack(
                    nav_link("Restaurant", "#restaurant"),
                    nav_link("Menu", "#menu"),
                    nav_link("Reserve", "#reserve"),
                    nav_link("Portfolio", "#portfolio"),
                    nav_link("Contact", "#contact"),
                    spacing="7",
                    display=["none", "none", "flex"],
                    align="center",
                ),
                rx.hstack(
                    rx.button(
                        "Reserve",
                        background=COLORS["gold"],
                        color=COLORS["deep"],
                        font_family=FONTS["body"],
                        font_weight="600",
                        font_size="0.8rem",
                        letter_spacing="0.08em",
                        text_transform="uppercase",
                        padding=f"0.4rem {SPACE['lg']}",
                        border_radius="5px",
                        border="none",
                        cursor="pointer",
                        transition="background 0.2s",
                        _hover={"background": COLORS["gold_light"]},
                        display=["none", "none", "flex"],
                    ),
                    rx.button(
                        rx.cond(AppState.menu_open, "✕", "☰"),
                        on_click=AppState.toggle_menu,
                        background="transparent",
                        color=COLORS["cream"],
                        font_size="1.4rem",
                        border="none",
                        cursor="pointer",
                        padding=SPACE["sm"],
                        display=["flex", "flex", "none"],
                    ),
                    spacing="3",
                    align="center",
                ),
                justify="between",
                align="center",
                width="100%",
            ),
            max_width="1200px",
            margin="0 auto",
            padding=f"0 {SPACE['xl']}",
        ),
        mobile_menu(),
        position="fixed",
        top="0",
        left="0",
        right="0",
        z_index="100",
        background=f"{COLORS['charcoal']}EE",
        backdrop_filter="blur(12px)",
        border_bottom=f"1px solid {COLORS['surface_2']}",
        padding_y=SPACE["lg"],
        width="100%",
    )
