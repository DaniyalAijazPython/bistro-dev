"""Developer portfolio section."""
import reflex as rx
from bistro_dev.styles import COLORS, FONTS, SPACE
from bistro_dev.data import DEVELOPER, PROJECTS, TESTIMONIALS


def skill_bar(skill: dict) -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.text(skill["icon"], font_size="1rem"),
            rx.text(
                skill["label"],
                font_family=FONTS["body"],
                font_size="0.88rem",
                color=COLORS["cream_dim"],
                font_weight="500",
            ),
            rx.spacer(),
            rx.text(
                f"{skill['level']}%",
                font_family=FONTS["mono"],
                font_size="0.75rem",
                color=COLORS["gold"],
            ),
            width="100%",
            align="center",
        ),
        rx.box(
            rx.box(
                height="100%",
                width=f"{skill['level']}%",
                background=f"linear-gradient(90deg, {COLORS['gold']}, {COLORS['gold_light']})",
                border_radius="100px",
                transition="width 1s ease",
            ),
            width="100%",
            height="6px",
            background=COLORS["surface_2"],
            border_radius="100px",
            overflow="hidden",
        ),
        spacing="2",
        width="100%",
    )


def project_card(project: dict) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(project["emoji"], font_size="1.8rem"),
                rx.spacer(),
                rx.link(
                    rx.text(
                        "↗",
                        font_size="1.1rem",
                        color=COLORS["muted"],
                        transition="color 0.2s",
                        _hover={"color": COLORS["gold"]},
                    ),
                    href=project["link"],
                    text_decoration="none",
                ),
                width="100%",
                align="center",
            ),
            rx.text(
                project["title"],
                font_family=FONTS["display"],
                font_size="1.2rem",
                font_weight="600",
                color=COLORS["cream"],
                line_height="1.3",
            ),
            rx.text(
                project["description"],
                font_family=FONTS["body"],
                font_size="0.875rem",
                color=COLORS["muted"],
                line_height="1.7",
            ),
            rx.flex(flex_wrap="wrap", 
                *[
                    rx.box(
                        rx.text(
                            tag,
                            font_family=FONTS["mono"],
                            font_size="0.65rem",
                            color=COLORS["code_green"],
                            letter_spacing="0.06em",
                        ),
                        background=f"{COLORS['code_green']}12",
                        border=f"1px solid {COLORS['code_green']}30",
                        border_radius="4px",
                        padding="2px 8px",
                    )
                    for tag in project["tags"]
                ],
                spacing="2",
            ),
            spacing="3",
            align="start",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['surface_2']}",
        border_radius="14px",
        padding=SPACE["xl"],
        transition="all 0.25s ease",
        _hover={
            "border_color": COLORS["gold_dim"],
            "transform": "translateY(-4px)",
            "box_shadow": f"0 16px 48px {COLORS['deep']}80",
        },
        flex="1",
        min_width="280px",
        max_width="380px",
    )


def testimonial_card(t: dict) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.text(
                "\u201c",
                font_family=FONTS["display"],
                font_size="4rem",
                color=COLORS["gold"],
                line_height="0.5",
                margin_bottom="8px",
            ),
            rx.text(
                t["quote"],
                font_family=FONTS["body"],
                font_size="0.95rem",
                color=COLORS["cream_dim"],
                line_height="1.75",
                font_style="italic",
            ),
            rx.box(
                width="32px", height="1px",
                background=COLORS["gold_dim"],
            ),
            rx.vstack(
                rx.text(
                    t["author"],
                    font_family=FONTS["body"],
                    font_size="0.88rem",
                    font_weight="600",
                    color=COLORS["cream"],
                ),
                rx.text(
                    t["role"],
                    font_family=FONTS["mono"],
                    font_size="0.72rem",
                    color=COLORS["muted"],
                    letter_spacing="0.06em",
                ),
                spacing="1",
                align="start",
            ),
            spacing="3",
            align="start",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['surface_2']}",
        border_radius="14px",
        padding=SPACE["xl"],
        flex="1",
        min_width="260px",
        max_width="380px",
    )


def portfolio_section() -> rx.Component:
    return rx.box(
        rx.box(
            # Header
            rx.vstack(
                rx.text(
                    "// full stack developer",
                    font_family=FONTS["mono"],
                    font_size="0.75rem",
                    color=COLORS["gold"],
                    letter_spacing="0.18em",
                ),
                rx.heading(
                    "Built with intent.",
                    font_family=FONTS["display"],
                    font_size=["2rem", "2.8rem", "3.5rem"],
                    font_weight="700",
                    color=COLORS["cream"],
                    as_="h2",
                ),
                rx.text(
                    DEVELOPER["bio"],
                    font_family=FONTS["body"],
                    font_size="1rem",
                    color=COLORS["muted"],
                    line_height="1.8",
                    max_width="620px",
                    text_align="center",
                ),
                spacing="4",
                align="center",
                text_align="center",
                margin_bottom=SPACE["3xl"],
            ),
            # Developer identity strip
            rx.box(
                rx.hstack(
                    rx.vstack(
                        rx.text(
                            DEVELOPER["name"],
                            font_family=FONTS["display"],
                            font_size="1.5rem",
                            font_weight="700",
                            color=COLORS["cream"],
                        ),
                        rx.text(
                            DEVELOPER["title"],
                            font_family=FONTS["mono"],
                            font_size="0.8rem",
                            color=COLORS["gold"],
                            letter_spacing="0.08em",
                        ),
                        spacing="1",
                        align="start",
                        flex="1",
                    ),
                    rx.hstack(
                        _social_link("GitHub", "https://github.com"),
                        _social_link("LinkedIn", "https://linkedin.com"),
                        _social_link("Twitter/X", "https://x.com"),
                        spacing="3",
                        flex_wrap="wrap",
                    ),
                    justify="between",
                    align="center",
                    flex_wrap="wrap",
                    spacing="4",
                ),
                background=COLORS["surface"],
                border=f"1px solid {COLORS['surface_2']}",
                border_radius="12px",
                padding=SPACE["xl"],
                margin_bottom=SPACE["3xl"],
            ),
            # Skills + Projects
            rx.hstack(
                # Skills
                rx.vstack(
                    rx.text(
                        "Tech Stack",
                        font_family=FONTS["mono"],
                        font_size="0.78rem",
                        color=COLORS["gold"],
                        letter_spacing="0.12em",
                        text_transform="uppercase",
                        margin_bottom=SPACE["md"],
                    ),
                    *[skill_bar(s) for s in DEVELOPER["stack"]],
                    spacing="4",
                    align="start",
                    background=COLORS["surface"],
                    border=f"1px solid {COLORS['surface_2']}",
                    border_radius="14px",
                    padding=SPACE["xl"],
                    flex="1",
                    min_width="280px",
                    max_width="400px",
                ),
                # Projects grid
                rx.vstack(
                    rx.text(
                        "Featured Projects",
                        font_family=FONTS["mono"],
                        font_size="0.78rem",
                        color=COLORS["gold"],
                        letter_spacing="0.12em",
                        text_transform="uppercase",
                        margin_bottom=SPACE["md"],
                    ),
                    rx.flex(
                        *[project_card(p) for p in PROJECTS],
                        flex_wrap="wrap",
                        gap=SPACE["lg"],
                    ),
                    spacing="0",
                    align="start",
                    flex="2",
                    min_width="280px",
                ),
                spacing="6",
                flex_wrap="wrap",
                align="start",
                margin_bottom=SPACE["3xl"],
            ),
            # Testimonials
            rx.vstack(
                rx.text(
                    "What people say",
                    font_family=FONTS["mono"],
                    font_size="0.78rem",
                    color=COLORS["gold"],
                    letter_spacing="0.12em",
                    text_transform="uppercase",
                    margin_bottom=SPACE["lg"],
                ),
                rx.flex(
                    *[testimonial_card(t) for t in TESTIMONIALS],
                    flex_wrap="wrap",
                    gap=SPACE["lg"],
                ),
                align="start",
                width="100%",
            ),
            max_width="1200px",
            margin="0 auto",
            padding=f"0 {SPACE['xl']}",
        ),
        padding_y=SPACE["4xl"],
        background=f"linear-gradient(180deg, {COLORS['deep']} 0%, {COLORS['charcoal']} 100%)",
        id="portfolio",
    )


def _social_link(label: str, href: str) -> rx.Component:
    return rx.link(
        rx.box(
            rx.text(
                label,
                font_family=FONTS["mono"],
                font_size="0.75rem",
                color=COLORS["muted"],
                letter_spacing="0.06em",
                transition="color 0.2s",
            ),
            background=COLORS["surface_2"],
            border=f"1px solid {COLORS['surface_2']}",
            border_radius="6px",
            padding=f"6px {SPACE['md']}",
            transition="border-color 0.2s",
            _hover={"border_color": COLORS["gold"]},
        ),
        href=href,
        text_decoration="none",
        is_external=True,
    )
