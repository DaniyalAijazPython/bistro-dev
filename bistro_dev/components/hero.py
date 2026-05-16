"""Hero section component."""
import reflex as rx
from bistro_dev.styles import COLORS, FONTS, SPACE


def hero() -> rx.Component:
    return rx.box(
        # Background gradient overlay
        rx.box(
            position="absolute",
            inset="0",
            background=(
                f"radial-gradient(ellipse at 60% 40%, {COLORS['gold_dim']}22 0%, transparent 60%), "
                f"linear-gradient(160deg, {COLORS['deep']} 0%, {COLORS['charcoal']} 50%, #1C1208 100%)"
            ),
        ),
        # Decorative grid
        rx.box(
            position="absolute",
            inset="0",
            background_image=(
                f"linear-gradient({COLORS['surface_2']}30 1px, transparent 1px), "
                f"linear-gradient(90deg, {COLORS['surface_2']}30 1px, transparent 1px)"
            ),
            background_size="60px 60px",
            opacity="0.3",
        ),
        # Content
        rx.box(
            rx.vstack(
                # Eyebrow label
                rx.hstack(
                    rx.box(width="32px", height="1px", background=COLORS["gold"]),
                    rx.text(
                        "// Est. 2024 · San Francisco",
                        font_family=FONTS["mono"],
                        font_size="0.75rem",
                        color=COLORS["gold"],
                        letter_spacing="0.15em",
                    ),
                    rx.box(width="32px", height="1px", background=COLORS["gold"]),
                    align="center",
                    spacing="3",
                ),
                # Main headline
                rx.vstack(
                    rx.text(
                        "Where",
                        font_family=FONTS["display"],
                        font_size=["3rem", "4.5rem", "6.5rem"],
                        font_weight="700",
                        color=COLORS["cream"],
                        line_height="1.05",
                        text_align="center",
                    ),
                    rx.hstack(
                        rx.text(
                            "Code",
                            font_family=FONTS["mono"],
                            font_size=["3rem", "4.5rem", "6.5rem"],
                            font_weight="700",
                            color=COLORS["gold"],
                            line_height="1.05",
                        ),
                        rx.text(
                            " meets ",
                            font_family=FONTS["display"],
                            font_size=["3rem", "4.5rem", "6.5rem"],
                            font_weight="700",
                            color=COLORS["cream"],
                            line_height="1.05",
                        ),
                        spacing="0",
                        align="baseline",
                        flex_wrap="wrap",
                        justify="center",
                    ),
                    rx.text(
                        "Cuisine.",
                        font_family=FONTS["display"],
                        font_size=["3rem", "4.5rem", "6.5rem"],
                        font_weight="700",
                        color=COLORS["cream"],
                        line_height="1.05",
                        text_align="center",
                        font_style="italic",
                    ),
                    spacing="0",
                    align="center",
                ),
                # Subheading
                rx.text(
                    "A fine dining bistro crafted by a full stack developer. "
                    "Every system, every plate — engineered with care.",
                    font_family=FONTS["body"],
                    font_size=["1rem", "1.15rem", "1.25rem"],
                    color=COLORS["muted"],
                    text_align="center",
                    max_width="560px",
                    line_height="1.7",
                ),
                # CTA buttons
                rx.hstack(
                    rx.link(
                        rx.button(
                            "Reserve a Table",
                            background=COLORS["gold"],
                            color=COLORS["deep"],
                            font_family=FONTS["body"],
                            font_weight="600",
                            font_size="0.9rem",
                            letter_spacing="0.06em",
                            text_transform="uppercase",
                            padding=f"{SPACE['md']} {SPACE['2xl']}",
                            border_radius="6px",
                            border="none",
                            cursor="pointer",
                            transition="all 0.2s ease",
                            _hover={
                                "background": COLORS["gold_light"],
                                "transform": "translateY(-2px)",
                                "box_shadow": f"0 8px 32px {COLORS['gold']}40",
                            },
                        ),
                        href="#reserve",
                        text_decoration="none",
                    ),
                    rx.link(
                        rx.button(
                            "View Portfolio",
                            background="transparent",
                            color=COLORS["gold"],
                            font_family=FONTS["body"],
                            font_weight="600",
                            font_size="0.9rem",
                            letter_spacing="0.06em",
                            text_transform="uppercase",
                            padding=f"{SPACE['md']} {SPACE['2xl']}",
                            border_radius="6px",
                            border=f"1.5px solid {COLORS['gold']}",
                            cursor="pointer",
                            transition="all 0.2s ease",
                            _hover={
                                "background": COLORS["gold"],
                                "color": COLORS["deep"],
                            },
                        ),
                        href="#portfolio",
                        text_decoration="none",
                    ),
                    spacing="4",
                    flex_wrap="wrap",
                    justify="center",
                ),
                # Stats strip
                rx.hstack(
                    _stat("300+", "Covers / Night"),
                    rx.box(width="1px", height="40px", background=COLORS["surface_2"]),
                    _stat("4.9★", "Avg. Rating"),
                    rx.box(width="1px", height="40px", background=COLORS["surface_2"]),
                    _stat("10+", "Years Dev"),
                    rx.box(width="1px", height="40px", background=COLORS["surface_2"]),
                    _stat("34%", "Waste Reduced"),
                    spacing="6",
                    flex_wrap="wrap",
                    justify="center",
                    padding_top=SPACE["xl"],
                    border_top=f"1px solid {COLORS['surface_2']}",
                    width="100%",
                ),
                spacing="7",
                align="center",
                max_width="780px",
                margin="0 auto",
                padding=f"0 {SPACE['xl']}",
            ),
            position="relative",
            z_index="1",
        ),
        position="relative",
        min_height="100vh",
        display="flex",
        align_items="center",
        justify_content="center",
        padding_top="80px",
        overflow="hidden",
        id="home",
    )


def _stat(value: str, label: str) -> rx.Component:
    return rx.vstack(
        rx.text(
            value,
            font_family=FONTS["display"],
            font_size="1.6rem",
            font_weight="700",
            color=COLORS["gold"],
        ),
        rx.text(
            label,
            font_family=FONTS["body"],
            font_size="0.72rem",
            color=COLORS["muted"],
            letter_spacing="0.08em",
            text_transform="uppercase",
        ),
        spacing="1",
        align="center",
    )
