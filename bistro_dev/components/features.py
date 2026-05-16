"""Extra feature components: newsletter signup, live ticker, dark code banner."""
import reflex as rx
from bistro_dev.styles import COLORS, FONTS, SPACE
from bistro_dev.state import AppState


# ─── Live ticker ──────────────────────────────────────────────────────────────

TICKER_ITEMS = [
    "🍽️  Seasonal truffle menu now available",
    "⚡  New reservation system v2.3 deployed",
    "🥂  Private dining available for up to 20 guests",
    "🐍  Stack: Python · Reflex · FastAPI · PostgreSQL",
    "📊  34% food waste reduction via ML forecasting",
    "🎉  Bistro Dev — 4.9★ on Google",
    "🔧  Open to freelance full stack projects",
]


def live_ticker() -> rx.Component:
    items_text = "   ·   ".join(TICKER_ITEMS) + "   ·   " + "   ·   ".join(TICKER_ITEMS)
    return rx.box(
        rx.box(
            rx.text(
                items_text,
                font_family=FONTS["mono"],
                font_size="0.75rem",
                color=COLORS["gold"],
                letter_spacing="0.05em",
                white_space="nowrap",
                animation="ticker 40s linear infinite",
                display="inline-block",
            ),
            overflow="hidden",
            width="100%",
        ),
        background=f"{COLORS['gold']}12",
        border_top=f"1px solid {COLORS['gold_dim']}",
        border_bottom=f"1px solid {COLORS['gold_dim']}",
        padding_y="10px",
        overflow="hidden",
        style={
            "@keyframes ticker": {
                "0%": {"transform": "translateX(0%)"},
                "100%": {"transform": "translateX(-50%)"},
            }
        },
    )


# ─── Newsletter ───────────────────────────────────────────────────────────────

class NewsletterState(rx.State):
    email: str = ""
    submitted: bool = False

    def submit(self):
        if "@" in self.email and "." in self.email:
            self.submitted = True

    def set_email(self, value: str):
        self.email = value


def newsletter_section() -> rx.Component:
    return rx.box(
        rx.box(
            rx.hstack(
                rx.vstack(
                    rx.text(
                        "Stay in the loop.",
                        font_family=FONTS["display"],
                        font_size=["1.5rem", "2rem", "2.4rem"],
                        font_weight="700",
                        color=COLORS["cream"],
                        line_height="1.2",
                    ),
                    rx.text(
                        "New menu releases, dev notes, and behind-the-scenes stories.",
                        font_family=FONTS["body"],
                        font_size="0.9rem",
                        color=COLORS["muted"],
                        line_height="1.6",
                    ),
                    spacing="2",
                    align="start",
                    flex="1",
                    min_width="240px",
                ),
                rx.cond(
                    NewsletterState.submitted,
                    rx.hstack(
                        rx.text("✅", font_size="1.2rem"),
                        rx.text(
                            "You're subscribed!",
                            font_family=FONTS["body"],
                            font_weight="600",
                            color=COLORS["gold"],
                        ),
                        align="center",
                        spacing="2",
                    ),
                    rx.hstack(
                        rx.input(
                            placeholder="your@email.com",
                            value=NewsletterState.email,
                            on_change=NewsletterState.set_email,
                            background=COLORS["surface"],
                            border=f"1px solid {COLORS['surface_2']}",
                            border_right="none",
                            border_radius="6px 0 0 6px",
                            color=COLORS["cream"],
                            font_family=FONTS["body"],
                            font_size="1rem",
                            # padding=f"{SPACE['md']} {SPACE['3xl']}",
                            outline="none",
                            width=["100%", "260px"],
                            _focus={"border_color": COLORS["gold"]},
                            _placeholder={"color": COLORS["muted"]},
                        ),
                        rx.button(
                            "Subscribe",
                            on_click=NewsletterState.submit,
                            background=COLORS["gold"],
                            color=COLORS["deep"],
                            font_family=FONTS["body"],
                            font_weight="600",
                            font_size="0.85rem",
                            padding=f"{SPACE['md']} {SPACE['lg']}",
                            border_radius="0 6px 6px 0",
                            border="none",
                            cursor="pointer",
                            white_space="nowrap",
                            transition="background 0.2s",
                            _hover={"background": COLORS["gold_light"]},
                        ),
                        spacing="0",
                        flex_wrap=["wrap", "nowrap"],
                    ),
                ),
                justify="between",
                align="center",
                flex_wrap="wrap",
                spacing="6",
            ),
            max_width="1200px",
            margin="0 auto",
            padding=f"0 {SPACE['xl']}",
        ),
        padding_y=SPACE["2xl"],
        background=COLORS["surface"],
        border_top=f"1px solid {COLORS['surface_2']}",
        border_bottom=f"1px solid {COLORS['surface_2']}",
    )


# ─── Code banner ─────────────────────────────────────────────────────────────

def code_banner() -> rx.Component:
    """A decorative section showing a snippet of the Reflex stack."""
    return rx.box(
        rx.box(
            rx.vstack(
                rx.text(
                    "// this site runs on",
                    font_family=FONTS["mono"],
                    font_size="0.72rem",
                    color=COLORS["muted"],
                    letter_spacing="0.12em",
                ),
                rx.hstack(
                    _tech_pill("⚡", "Reflex"),
                    _tech_pill("🐍", "Python"),
                    _tech_pill("🚀", "FastAPI"),
                    _tech_pill("🐘", "PostgreSQL"),
                    _tech_pill("🐳", "Docker"),
                    flex_wrap="wrap",
                    spacing="3",
                ),
                rx.box(
                    rx.text(
                        """import reflex as rx

class BistroState(rx.State):
    covers_tonight: int = 0

    @rx.event
    async def seat_guest(self):
        self.covers_tonight += 1""",
                        font_family=FONTS["mono"],
                        font_size=["0.72rem", "0.8rem"],
                        color=COLORS["code_green"],
                        white_space="pre",
                        line_height="1.7",
                    ),
                    background=COLORS["deep"],
                    border=f"1px solid {COLORS['surface_2']}",
                    border_radius="10px",
                    padding=SPACE["xl"],
                    overflow_x="auto",
                    width="100%",
                    max_width="600px",
                ),
                spacing="4",
                align="center",
            ),
            max_width="1200px",
            margin="0 auto",
            padding=f"0 {SPACE['xl']}",
            text_align="center",
            display="flex",
            flex_direction="column",
            align_items="center",
        ),
        padding_y=SPACE["3xl"],
        background=COLORS["charcoal"],
    )


def _tech_pill(icon: str, label: str) -> rx.Component:
    return rx.hstack(
        rx.text(icon, font_size="0.9rem"),
        rx.text(
            label,
            font_family=FONTS["mono"],
            font_size="0.78rem",
            color=COLORS["cream_dim"],
            font_weight="500",
        ),
        spacing="2",
        align="center",
        background=COLORS["surface"],
        border=f"1px solid {COLORS['surface_2']}",
        border_radius="100px",
        padding=f"6px {SPACE['md']}",
    )
