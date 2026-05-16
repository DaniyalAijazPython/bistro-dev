"""Restaurant about/story section."""
import reflex as rx
from bistro_dev.styles import COLORS, FONTS, SPACE
from bistro_dev.data import RESTAURANT


def restaurant_section() -> rx.Component:
    return rx.box(
        rx.box(
            rx.hstack(
                # Left: Story
                rx.vstack(
                    rx.text(
                        "// our story",
                        font_family=FONTS["mono"],
                        font_size="0.75rem",
                        color=COLORS["gold"],
                        letter_spacing="0.18em",
                    ),
                    rx.heading(
                        "A kitchen built like a codebase.",
                        font_family=FONTS["display"],
                        font_size=["1.8rem", "2.4rem", "3rem"],
                        font_weight="700",
                        color=COLORS["cream"],
                        line_height="1.2",
                        as_="h2",
                    ),
                    rx.box(
                        width="48px",
                        height="2px",
                        background=f"linear-gradient(90deg, {COLORS['gold']}, transparent)",
                    ),
                    rx.text(
                        RESTAURANT["story"],
                        font_family=FONTS["body"],
                        font_size="1.05rem",
                        color=COLORS["muted"],
                        line_height="1.85",
                        max_width="500px",
                    ),
                    rx.hstack(
                        _info_pill("📍", RESTAURANT["address"]),
                        flex_wrap="wrap",
                    ),
                    rx.hstack(
                        _info_pill("📞", RESTAURANT["phone"]),
                        _info_pill("✉️", RESTAURANT["email"]),
                        flex_wrap="wrap",
                        spacing="3",
                    ),
                    spacing="5",
                    align="start",
                    flex="1",
                    min_width="300px",
                ),
                # Right: Hours
                rx.vstack(
                    rx.box(
                        rx.vstack(
                            rx.text(
                                "Opening Hours",
                                font_family=FONTS["mono"],
                                font_size="0.78rem",
                                color=COLORS["gold"],
                                letter_spacing="0.12em",
                                text_transform="uppercase",
                                margin_bottom=SPACE["md"],
                            ),
                            *[
                                rx.hstack(
                                    rx.text(
                                        day,
                                        font_family=FONTS["body"],
                                        font_size="0.9rem",
                                        color=COLORS["cream_dim"],
                                        font_weight="500",
                                    ),
                                    rx.spacer(),
                                    rx.text(
                                        hours,
                                        font_family=FONTS["mono"],
                                        font_size="0.82rem",
                                        color=COLORS["gold"] if hours != "Closed" else COLORS["muted"],
                                    ),
                                    width="100%",
                                    border_bottom=f"1px solid {COLORS['surface_2']}",
                                    padding_bottom=SPACE["sm"],
                                )
                                for day, hours in RESTAURANT["hours"].items()
                            ],
                            align="start",
                            width="100%",
                        ),
                        background=COLORS["surface"],
                        border=f"1px solid {COLORS['surface_2']}",
                        border_radius="12px",
                        padding=SPACE["xl"],
                        width="100%",
                    ),
                    # Atmosphere tags
                    rx.flex(flex_wrap="wrap", 
                        *[
                            rx.box(
                                rx.text(
                                    tag,
                                    font_family=FONTS["mono"],
                                    font_size="0.75rem",
                                    color=COLORS["gold"],
                                ),
                                background=f"{COLORS['gold']}12",
                                border=f"1px solid {COLORS['gold_dim']}",
                                border_radius="4px",
                                padding=f"4px 12px",
                            )
                            for tag in [
                                "Fine Dining",
                                "Seasonal Menu",
                                "Natural Wine",
                                "Private Events",
                                "Tasting Menu",
                                "Chef's Table",
                            ]
                        ],
                        spacing="2",
                    ),
                    spacing="4",
                    flex="1",
                    min_width="300px",
                    max_width="480px",
                ),
                spacing="8",
                flex_wrap="wrap",
                align="start",
            ),
            max_width="1200px",
            margin="0 auto",
            padding=f"0 {SPACE['xl']}",
        ),
        padding_y=SPACE["4xl"],
        background=COLORS["charcoal"],
        id="restaurant",
    )


def _info_pill(icon: str, text: str) -> rx.Component:
    return rx.hstack(
        rx.text(icon, font_size="0.9rem"),
        rx.text(
            text,
            font_family=FONTS["body"],
            font_size="0.85rem",
            color=COLORS["muted"],
        ),
        align="center",
        background=COLORS["surface"],
        border=f"1px solid {COLORS['surface_2']}",
        border_radius="100px",
        padding=f"6px {SPACE['md']}",
    )
