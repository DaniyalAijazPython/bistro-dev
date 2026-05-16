"""Footer component."""
import reflex as rx
from bistro_dev.styles import COLORS, FONTS, SPACE


def footer() -> rx.Component:
    return rx.box(
        rx.box(
            rx.hstack(
                # Brand
                rx.vstack(
                    rx.hstack(
                        rx.text(
                            "Bistro",
                            font_family=FONTS["display"],
                            font_size="1.3rem",
                            font_weight="700",
                            color=COLORS["cream"],
                        ),
                        rx.text(
                            "Dev",
                            font_family=FONTS["mono"],
                            font_size="1.3rem",
                            font_weight="700",
                            color=COLORS["gold"],
                        ),
                        spacing="1",
                    ),
                    rx.text(
                        "Where code meets cuisine.",
                        font_family=FONTS["body"],
                        font_size="0.85rem",
                        color=COLORS["muted"],
                        font_style="italic",
                    ),
                    rx.text(
                        "42 Rue du Code · San Francisco, CA",
                        font_family=FONTS["mono"],
                        font_size="0.72rem",
                        color=COLORS["muted"],
                        letter_spacing="0.06em",
                    ),
                    spacing="2",
                    align="start",
                    flex="1",
                ),
                # Quick links
                rx.vstack(
                    rx.text(
                        "Navigate",
                        font_family=FONTS["mono"],
                        font_size="0.72rem",
                        color=COLORS["gold"],
                        letter_spacing="0.12em",
                        text_transform="uppercase",
                        margin_bottom=SPACE["sm"],
                    ),
                    *[
                        rx.link(
                            label,
                            href=href,
                            font_family=FONTS["body"],
                            font_size="0.85rem",
                            color=COLORS["muted"],
                            text_decoration="none",
                            transition="color 0.2s",
                            _hover={"color": COLORS["gold"]},
                        )
                        for label, href in [
                            ("Restaurant", "#restaurant"),
                            ("Menu", "#menu"),
                            ("Reserve", "#reserve"),
                            ("Portfolio", "#portfolio"),
                            ("Contact", "#contact"),
                        ]
                    ],
                    spacing="2",
                    align="start",
                ),
                # Stack
                rx.vstack(
                    rx.text(
                        "Built With",
                        font_family=FONTS["mono"],
                        font_size="0.72rem",
                        color=COLORS["gold"],
                        letter_spacing="0.12em",
                        text_transform="uppercase",
                        margin_bottom=SPACE["sm"],
                    ),
                    *[
                        rx.text(
                            item,
                            font_family=FONTS["mono"],
                            font_size="0.78rem",
                            color=COLORS["muted"],
                        )
                        for item in [
                            "Python Reflex",
                            "FastAPI",
                            "PostgreSQL",
                            "Redis",
                            "Docker",
                        ]
                    ],
                    spacing="2",
                    align="start",
                ),
                justify="between",
                flex_wrap="wrap",
                spacing="8",
                align="start",
                width="100%",
            ),
            rx.box(
                width="100%", height="1px",
                background=f"linear-gradient(90deg, transparent, {COLORS['surface_2']}, transparent)",
                margin_y=SPACE["xl"],
            ),
            rx.hstack(
                rx.text(
                    "© 2024 Bistro Dev · All rights reserved",
                    font_family=FONTS["mono"],
                    font_size="0.72rem",
                    color=COLORS["muted"],
                ),
                rx.text(
                    "Crafted with ❤️ & ☕ in San Francisco",
                    font_family=FONTS["mono"],
                    font_size="0.72rem",
                    color=COLORS["muted"],
                ),
                justify="between",
                flex_wrap="wrap",
                spacing="4",
                width="100%",
            ),
            max_width="1200px",
            margin="0 auto",
            padding=f"0 {SPACE['xl']}",
        ),
        padding_y=SPACE["2xl"],
        background=COLORS["deep"],
        border_top=f"1px solid {COLORS['surface_2']}",
    )
