"""Chef's Table page — /chef."""
import reflex as rx
from bistro_dev.styles import COLORS, FONTS, SPACE
from bistro_dev.components.navbar import navbar
from bistro_dev.components.footer import footer
from bistro_dev.components.features import newsletter_section


CHEF = {
    "name": "Chef Éric Blanc",
    "title": "Head Chef & Co-Founder",
    "bio": (
        "Trained under three Michelin-starred kitchens across Lyon, Tokyo, and Copenhagen, "
        "Éric brings a rigorous, ingredient-first philosophy to Bistro Dev. "
        "His menus are written like well-factored code — modular, seasonal, and obsessively documented."
    ),
    "philosophy": (
        "Every dish begins with a constraint: one hero ingredient, sourced within 150 miles. "
        "From there it's iteration — testing, tasting, refactoring. We ship nothing until it's right."
    ),
    "awards": [
        "🌟 Michelin Bib Gourmand 2024",
        "🏆 SF Chronicle Top 100 Restaurants 2024",
        "🍷 Wine Spectator Award of Excellence",
        "👨‍🍳 James Beard Semi-Finalist 2023",
    ],
}

TASTING_MENU = [
    {
        "course": "Amuse-Bouche",
        "dish": "Oyster, Yuzu Gel, Caviar",
        "note": "A single bite. Sets the tone.",
        "wine": "NV Billecart-Salmon Blanc de Blancs",
    },
    {
        "course": "I",
        "dish": "Smoked Eel & Green Apple",
        "note": "Cold-smoked in-house for 6 hours. Tartness cuts the richness.",
        "wine": "2022 Domaine Weinbach Riesling, Alsace",
    },
    {
        "course": "II",
        "dish": "Hokkaido Scallop, Cauliflower, Roe",
        "note": "Scallop seared à la plancha, cauliflower three ways.",
        "wine": "2021 Raveneau Chablis 1er Cru",
    },
    {
        "course": "III",
        "dish": "Wild Mushroom Consommé",
        "note": "Double-clarified. 48-hour mushroom reduction. A pause before the mains.",
        "wine": "—",
    },
    {
        "course": "IV",
        "dish": "Aged Duck Breast, Cherry, Chicory",
        "note": "7-day dry-aged Moulard duck. Cherry gastrique from our garden.",
        "wine": "2019 Gevrey-Chambertin, Rossignol-Trapet",
    },
    {
        "course": "V",
        "dish": "Aged Comté & Honey Comb",
        "note": "A gentle bridge. 18-month Comté, local raw honey.",
        "wine": "2018 Château d'Yquem (pour, 30ml)",
    },
    {
        "course": "VI",
        "dish": "Dark Chocolate, Fermented Cherry, Miso",
        "note": "Valrhona Guanaja 70%. Miso caramel cuts sweetness.",
        "wine": "NV Banyuls Grand Cru",
    },
    {
        "course": "Mignardises",
        "dish": "Seasonal petit fours",
        "note": "Three bites. End as you started — curious.",
        "wine": "Chamomile tisane or espresso",
    },
]


def course_row(course: dict, index: int) -> rx.Component:
    return rx.hstack(
        # Course number
        rx.box(
            rx.text(
                course["course"],
                font_family=FONTS["mono"],
                font_size="0.7rem",
                color=COLORS["gold"],
                letter_spacing="0.1em",
                text_align="center",
            ),
            min_width="48px",
            padding_top="4px",
        ),
        # Vertical line
        rx.box(
            width="1px",
            background=f"linear-gradient(180deg, {COLORS['gold_dim']}, {COLORS['surface_2']})",
            align_self="stretch",
            margin_x=SPACE["md"],
        ),
        # Content
        rx.vstack(
            rx.text(
                course["dish"],
                font_family=FONTS["display"],
                font_size="1.1rem",
                font_weight="600",
                color=COLORS["cream"],
            ),
            rx.text(
                course["note"],
                font_family=FONTS["body"],
                font_size="0.85rem",
                color=COLORS["muted"],
                font_style="italic",
                line_height="1.6",
            ),
            rx.hstack(
                rx.text("🍷", font_size="0.8rem"),
                rx.text(
                    course["wine"],
                    font_family=FONTS["mono"],
                    font_size="0.72rem",
                    color=COLORS["gold_dim"] if course["wine"] != "—" else COLORS["muted"],
                    letter_spacing="0.04em",
                ),
                spacing="2",
                align="center",
            ),
            spacing="1",
            align="start",
            flex="1",
        ),
        spacing="0",
        width="100%",
        padding_y=SPACE["lg"],
        border_bottom=f"1px solid {COLORS['surface_2']}",
        _last={"border_bottom": "none"},
        align="start",
    )


def chef_page() -> rx.Component:
    return rx.box(
        rx.el.link(
            rel="stylesheet",
            href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400;1,700&family=DM+Sans:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500;600&display=swap",
        ),
        navbar(),
        # Hero
        rx.box(
            rx.box(
                position="absolute", inset="0",
                background=f"radial-gradient(ellipse at 30% 50%, {COLORS['gold_dim']}18 0%, transparent 60%), linear-gradient(160deg, {COLORS['deep']} 0%, {COLORS['charcoal']} 100%)",
            ),
            rx.box(
                rx.vstack(
                    rx.text(
                        "// chef's table",
                        font_family=FONTS["mono"],
                        font_size="0.75rem",
                        color=COLORS["gold"],
                        letter_spacing="0.18em",
                    ),
                    rx.heading(
                        CHEF["name"],
                        font_family=FONTS["display"],
                        font_size=["2.5rem", "4rem", "5rem"],
                        font_weight="700",
                        color=COLORS["cream"],
                        font_style="italic",
                        as_="h1",
                        line_height="1.1",
                        text_align="center",
                    ),
                    rx.text(
                        CHEF["title"],
                        font_family=FONTS["mono"],
                        font_size="0.88rem",
                        color=COLORS["gold"],
                        letter_spacing="0.12em",
                        text_transform="uppercase",
                    ),
                    spacing="4",
                    align="center",
                ),
                position="relative",
                z_index="1",
                max_width="1200px",
                margin="0 auto",
                padding=f"0 {SPACE['xl']}",
            ),
            position="relative",
            min_height="50vh",
            display="flex",
            align_items="center",
            justify_content="center",
            padding_top="100px",
            overflow="hidden",
        ),
        # Body
        rx.box(
            rx.hstack(
                # Left: bio + awards
                rx.vstack(
                    rx.text(
                        "About Éric",
                        font_family=FONTS["mono"],
                        font_size="0.72rem",
                        color=COLORS["gold"],
                        letter_spacing="0.12em",
                        text_transform="uppercase",
                    ),
                    rx.text(
                        CHEF["bio"],
                        font_family=FONTS["body"],
                        font_size="1rem",
                        color=COLORS["muted"],
                        line_height="1.85",
                    ),
                    rx.text(
                        "Philosophy",
                        font_family=FONTS["mono"],
                        font_size="0.72rem",
                        color=COLORS["gold"],
                        letter_spacing="0.12em",
                        text_transform="uppercase",
                        margin_top=SPACE["lg"],
                    ),
                    rx.text(
                        CHEF["philosophy"],
                        font_family=FONTS["body"],
                        font_size="0.95rem",
                        color=COLORS["muted"],
                        font_style="italic",
                        line_height="1.85",
                        border_left=f"3px solid {COLORS['gold']}",
                        padding_left=SPACE["lg"],
                    ),
                    rx.text(
                        "Recognition",
                        font_family=FONTS["mono"],
                        font_size="0.72rem",
                        color=COLORS["gold"],
                        letter_spacing="0.12em",
                        text_transform="uppercase",
                        margin_top=SPACE["lg"],
                    ),
                    rx.vstack(
                        *[
                            rx.text(
                                award,
                                font_family=FONTS["body"],
                                font_size="0.92rem",
                                color=COLORS["cream_dim"],
                                padding_y=SPACE["xs"],
                            )
                            for award in CHEF["awards"]
                        ],
                        spacing="1",
                        align="start",
                    ),
                    spacing="3",
                    align="start",
                    flex="1",
                    min_width="280px",
                ),
                # Right: tasting menu
                rx.vstack(
                    rx.hstack(
                        rx.vstack(
                            rx.text(
                                "Tasting Menu",
                                font_family=FONTS["display"],
                                font_size="1.4rem",
                                font_weight="700",
                                color=COLORS["cream"],
                            ),
                            rx.text(
                                "8 courses · wine pairing available",
                                font_family=FONTS["mono"],
                                font_size="0.72rem",
                                color=COLORS["muted"],
                                letter_spacing="0.06em",
                            ),
                            spacing="1",
                            align="start",
                        ),
                        rx.vstack(
                            rx.text(
                                "$195",
                                font_family=FONTS["display"],
                                font_size="1.8rem",
                                font_weight="700",
                                color=COLORS["gold"],
                            ),
                            rx.text(
                                "per person",
                                font_family=FONTS["mono"],
                                font_size="0.7rem",
                                color=COLORS["muted"],
                            ),
                            spacing="0",
                            align="end",
                        ),
                        justify="between",
                        width="100%",
                        align="end",
                    ),
                    rx.box(
                        *[course_row(c, i) for i, c in enumerate(TASTING_MENU)],
                        width="100%",
                    ),
                    rx.link(
                        rx.button(
                            "Reserve the Chef's Table →",
                            background=COLORS["gold"],
                            color=COLORS["deep"],
                            font_family=FONTS["body"],
                            font_weight="600",
                            font_size="0.9rem",
                            letter_spacing="0.06em",
                            text_transform="uppercase",
                            padding=f"{SPACE['md']} {SPACE['xl']}",
                            border_radius="6px",
                            border="none",
                            cursor="pointer",
                            width="100%",
                            margin_top=SPACE["lg"],
                            transition="all 0.2s",
                            _hover={"background": COLORS["gold_light"], "transform": "translateY(-2px)"},
                        ),
                        href="/#reserve",
                        text_decoration="none",
                        width="100%",
                    ),
                    spacing="4",
                    align="start",
                    flex="1",
                    min_width="300px",
                    background=COLORS["surface"],
                    border=f"1px solid {COLORS['surface_2']}",
                    border_radius="16px",
                    padding=SPACE["xl"],
                ),
                spacing="9",
                flex_wrap="wrap",
                align="start",
            ),
            max_width="1200px",
            margin="0 auto",
            padding=f"{SPACE['3xl']} {SPACE['xl']}",
        ),
        newsletter_section(),
        footer(),
        background=COLORS["charcoal"],
        color=COLORS["cream"],
        font_family=FONTS["body"],
        min_height="100vh",
    )
