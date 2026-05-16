"""Restaurant menu section."""
import reflex as rx
from bistro_dev.styles import COLORS, FONTS, SPACE
from bistro_dev.state import AppState
from bistro_dev.data import MENU

CATEGORIES = ["starters", "mains", "desserts"]

TAG_COLORS = {
    "vegetarian": (COLORS["code_green"], "#16803020"),
    "vegan":      (COLORS["code_blue"],  "#2563eb20"),
    "chef's pick":(COLORS["gold"],       f"{COLORS['gold']}20"),
}


def tag_badge(tag: str | None) -> rx.Component:
    if tag is None:
        return rx.fragment()
    fg, bg = TAG_COLORS.get(tag, (COLORS["muted"], COLORS["surface_2"]))
    return rx.box(
        rx.text(tag, font_family=FONTS["mono"], font_size="0.65rem", color=fg, letter_spacing="0.08em"),
        background=bg,
        border=f"1px solid {fg}40",
        border_radius="4px",
        padding="2px 8px",
    )


def menu_item(item: dict) -> rx.Component:
    return rx.hstack(
        rx.vstack(
            rx.hstack(
                rx.text(
                    item["name"],
                    font_family=FONTS["display"],
                    font_size="1.05rem",
                    font_weight="600",
                    color=COLORS["cream"],
                ),
                tag_badge(item.get("tag")),
                align="center",
                flex_wrap="wrap",
                spacing="2",
            ),
            rx.text(
                item["description"],
                font_family=FONTS["body"],
                font_size="0.88rem",
                color=COLORS["muted"],
                line_height="1.6",
            ),
            spacing="1",
            align="start",
            flex="1",
        ),
        rx.text(
            item["price"],
            font_family=FONTS["mono"],
            font_size="1rem",
            font_weight="600",
            color=COLORS["gold"],
            white_space="nowrap",
        ),
        justify="between",
        align="start",
        width="100%",
        padding_y=SPACE["lg"],
        border_bottom=f"1px solid {COLORS['surface_2']}",
        _last={"border_bottom": "none"},
    )


def category_tab(label: str) -> rx.Component:
    return rx.button(
        label.capitalize(),
        on_click=AppState.set_menu_category(label),
        font_family=FONTS["body"],
        font_weight="500",
        font_size="0.88rem",
        letter_spacing="0.06em",
        text_transform="uppercase",
        padding=f"{SPACE['sm']} {SPACE['lg']}",
        border_radius="6px",
        border="none",
        cursor="pointer",
        transition="all 0.2s ease",
        background=rx.cond(
            AppState.active_menu_category == label,
            COLORS["gold"],
            COLORS["surface"],
        ),
        color=rx.cond(
            AppState.active_menu_category == label,
            COLORS["deep"],
            COLORS["muted"],
        ),
        _hover={
            "background": rx.cond(
                AppState.active_menu_category == label,
                COLORS["gold_light"],
                COLORS["surface_2"],
            ),
        },
    )


def menu_section() -> rx.Component:
    return rx.box(
        rx.box(
            # Header
            rx.vstack(
                rx.text(
                    "// la carte",
                    font_family=FONTS["mono"],
                    font_size="0.75rem",
                    color=COLORS["gold"],
                    letter_spacing="0.18em",
                ),
                rx.heading(
                    "Seasonal Menu",
                    font_family=FONTS["display"],
                    font_size=["2rem", "2.8rem", "3.5rem"],
                    font_weight="700",
                    color=COLORS["cream"],
                    as_="h2",
                ),
                rx.text(
                    "All ingredients sourced from local farms. Menu changes with the seasons.",
                    font_family=FONTS["body"],
                    font_size="0.95rem",
                    color=COLORS["muted"],
                ),
                # Category tabs
                rx.hstack(
                    *[category_tab(cat) for cat in CATEGORIES],
                    spacing="2",
                    flex_wrap="wrap",
                ),
                spacing="4",
                align="center",
                text_align="center",
                margin_bottom=SPACE["2xl"],
            ),
            # Menu items grid
            rx.box(
                # Starters
                rx.cond(
                    AppState.active_menu_category == "starters",
                    rx.vstack(
                        *[menu_item(item) for item in MENU["starters"]],
                        spacing="0",
                        width="100%",
                    ),
                ),
                # Mains
                rx.cond(
                    AppState.active_menu_category == "mains",
                    rx.vstack(
                        *[menu_item(item) for item in MENU["mains"]],
                        spacing="0",
                        width="100%",
                    ),
                ),
                # Desserts
                rx.cond(
                    AppState.active_menu_category == "desserts",
                    rx.vstack(
                        *[menu_item(item) for item in MENU["desserts"]],
                        spacing="0",
                        width="100%",
                    ),
                ),
                background=COLORS["surface"],
                border=f"1px solid {COLORS['surface_2']}",
                border_radius="16px",
                padding=f"{SPACE['xl']} {SPACE['2xl']}",
                max_width="780px",
                margin="0 auto",
                width="100%",
            ),
            max_width="1200px",
            margin="0 auto",
            padding=f"0 {SPACE['xl']}",
        ),
        padding_y=SPACE["4xl"],
        background=f"linear-gradient(180deg, {COLORS['deep']} 0%, {COLORS['charcoal']} 100%)",
        id="menu",
    )
