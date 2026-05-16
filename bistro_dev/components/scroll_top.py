"""Scroll to top floating button."""
import reflex as rx
from bistro_dev.styles import COLORS, FONTS


def scroll_to_top_button() -> rx.Component:
    return rx.link(
        rx.box(
            rx.text("↑", font_size="1.1rem", color=COLORS["deep"], font_weight="700"),
            position="fixed",
            bottom="2rem",
            right="2rem",
            width="44px",
            height="44px",
            background=COLORS["gold"],
            border_radius="50%",
            display="flex",
            align_items="center",
            justify_content="center",
            box_shadow=f"0 4px 20px {COLORS['gold']}50",
            cursor="pointer",
            transition="all 0.2s ease",
            z_index="99",
            _hover={
                "background": COLORS["gold_light"],
                "transform": "translateY(-3px)",
                "box_shadow": f"0 8px 32px {COLORS['gold']}60",
            },
        ),
        href="#home",
        text_decoration="none",
    )
