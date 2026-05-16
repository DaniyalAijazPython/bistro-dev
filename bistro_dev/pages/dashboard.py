"""Live Analytics Dashboard page — /dashboard."""
import reflex as rx
from pydantic import BaseModel
from bistro_dev.styles import COLORS, FONTS, SPACE
from bistro_dev.components.navbar import navbar
from bistro_dev.components.footer import footer


# ─── Typed models (pydantic) ─────────────────────────────────────────────────

class KitchenTicket(BaseModel):
    table: int
    items: str
    status: str
    elapsed: int


class PopularDish(BaseModel):
    name: str
    orders: int
    pct: int


# ─── State ────────────────────────────────────────────────────────────────────

class DashboardState(rx.State):
    covers_tonight: int = 142
    revenue_mtd: float = 48320.50
    avg_check: float = 87.40
    reservations_today: int = 38
    no_show_rate: float = 4.2

    kitchen_queue: list[KitchenTicket] = [
        KitchenTicket(table=4,  items="Duck ×2, Risotto ×1",    status="in_kitchen", elapsed=8),
        KitchenTicket(table=7,  items="Ribeye ×1, Branzino ×1", status="in_kitchen", elapsed=3),
        KitchenTicket(table=12, items="Carpaccio ×2, Soup ×1",  status="open",       elapsed=1),
    ]

    popular: list[PopularDish] = [
        PopularDish(name="Pan-Seared Duck Breast", orders=94, pct=95),
        PopularDish(name="Dry-Aged Ribeye 250g",   orders=61, pct=62),
        PopularDish(name="Black Truffle Risotto",  orders=78, pct=79),
        PopularDish(name="Grilled Branzino",       orders=55, pct=56),
        PopularDish(name="Wagyu Carpaccio",        orders=49, pct=50),
    ]

    def refresh(self):
        import random
        self.covers_tonight = random.randint(120, 180)
        self.avg_check = round(random.uniform(75, 110), 2)
        self.reservations_today = random.randint(30, 50)


# ─── Components ───────────────────────────────────────────────────────────────

def kpi_card(label: str, value: rx.Var, delta: str = "", positive: bool = True) -> rx.Component:
    delta_color = COLORS["code_green"] if positive else COLORS["red"]
    return rx.box(
        rx.vstack(
            rx.text(label, font_family=FONTS["mono"], font_size="0.7rem", color=COLORS["muted"],
                    letter_spacing="0.1em", text_transform="uppercase"),
            rx.text(value, font_family=FONTS["display"], font_size="2rem", font_weight="700", color=COLORS["cream"]),
            rx.cond(
                delta != "",
                rx.hstack(
                    rx.text(delta, font_family=FONTS["mono"], font_size="0.75rem", color=delta_color),
                    rx.text("vs last week", font_family=FONTS["mono"], font_size="0.7rem", color=COLORS["muted"]),
                    spacing="2", align="center",
                ),
            ),
            spacing="2", align="start",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['surface_2']}",
        border_radius="12px",
        padding=SPACE["xl"],
        flex="1",
        min_width="160px",
        _hover={"border_color": COLORS["gold_dim"]},
    )


def kitchen_ticket(ticket: KitchenTicket) -> rx.Component:
    return rx.box(
        rx.hstack(
            rx.box(
                rx.text(
                    ticket["table"],
                    font_family=FONTS["mono"], font_size="1.1rem", font_weight="700", color=COLORS["cream"],
                ),
                background=rx.cond(ticket["status"] == "in_kitchen", COLORS["gold"] + "33", COLORS["code_blue"] + "33"),
                border=rx.cond(
                    ticket["status"] == "in_kitchen",
                    f"2px solid {COLORS['gold']}",
                    f"2px solid {COLORS['code_blue']}",
                ),
                border_radius="8px",
                padding=f"6px {SPACE['md']}",
                min_width="48px",
                text_align="center",
            ),
            rx.vstack(
                rx.text(ticket["items"], font_family=FONTS["body"], font_size="0.88rem", color=COLORS["cream_dim"]),
                rx.hstack(
                    rx.text(ticket["status"], font_family=FONTS["mono"], font_size="0.7rem", color=COLORS["gold"]),
                    rx.text("·", color=COLORS["muted"]),
                    rx.text(ticket["elapsed"], font_family=FONTS["mono"], font_size="0.7rem", color=COLORS["muted"]),
                    rx.text("min", font_family=FONTS["mono"], font_size="0.7rem", color=COLORS["muted"]),
                    spacing="1", align="center",
                ),
                spacing="1", align="start",
            ),
            spacing="3", align="center",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['surface_2']}",
        border_radius="10px",
        padding=f"{SPACE['md']} {SPACE['lg']}",
        width="100%",
    )


def dish_row(dish: PopularDish) -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.text(dish["name"], font_family=FONTS["body"], font_size="0.88rem", color=COLORS["cream_dim"], flex="1"),
            rx.text(dish["orders"], font_family=FONTS["mono"], font_size="0.75rem", color=COLORS["gold"]),
            justify="between", width="100%",
        ),
        rx.box(
            rx.box(
                height="100%",
                width=dish["pct"].to(str) + "%",
                background=f"linear-gradient(90deg, {COLORS['gold']}, {COLORS['gold_light']})",
                border_radius="100px",
            ),
            width="100%", height="4px", background=COLORS["surface_2"], border_radius="100px", overflow="hidden",
        ),
        spacing="1", width="100%",
    )


def mini_bar(values: list, color: str) -> rx.Component:
    max_v = max(v for v in values if v > 0) or 1
    return rx.hstack(
        *[
            rx.box(
                height=f"{int(v / max_v * 40)}px",
                width="10px",
                background=color if v > 0 else COLORS["surface_2"],
                border_radius="2px 2px 0 0",
                align_self="flex-end",
            )
            for v in values
        ],
        spacing="1", align="end", height="44px",
    )


def _health_chip(label: str, status: str) -> rx.Component:
    color = COLORS["code_green"] if status in ("online", "synced") else COLORS["red"]
    return rx.hstack(
        rx.box(width="6px", height="6px", border_radius="50%", background=color),
        rx.text(label, font_family=FONTS["mono"], font_size="0.75rem", color=COLORS["cream_dim"]),
        spacing="2", align="center",
        background=COLORS["surface_2"], border_radius="6px", padding=f"5px {SPACE['md']}",
    )


# ─── Page ─────────────────────────────────────────────────────────────────────

def dashboard() -> rx.Component:
    return rx.box(
        rx.el.link(rel="stylesheet", href=(
            "https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700"
            "&family=DM+Sans:wght@300;400;500;600;700"
            "&family=JetBrains+Mono:wght@400;500;600&display=swap"
        )),
        navbar(),
        rx.box(
            # Header
            rx.hstack(
                rx.vstack(
                    rx.text("// operations center", font_family=FONTS["mono"], font_size="0.72rem",
                            color=COLORS["gold"], letter_spacing="0.15em"),
                    rx.heading("Live Dashboard", font_family=FONTS["display"], font_size=["1.8rem", "2.5rem"],
                               font_weight="700", color=COLORS["cream"], as_="h1"),
                    spacing="1", align="start",
                ),
                rx.button(
                    "↻  Refresh", on_click=DashboardState.refresh,
                    background="transparent", color=COLORS["gold"],
                    font_family=FONTS["mono"], font_size="0.82rem",
                    border=f"1px solid {COLORS['gold_dim']}", border_radius="6px",
                    padding=f"{SPACE['sm']} {SPACE['lg']}", cursor="pointer",
                    _hover={"background": f"{COLORS['gold']}18"},
                ),
                justify="between", align="end", width="100%", margin_bottom=SPACE["2xl"],
            ),
            # KPIs
            rx.flex(
                kpi_card("Covers Tonight",  DashboardState.covers_tonight,    delta="↑ 12%"),
                kpi_card("Revenue MTD",     "$48,320",                         delta="↑ 8%"),
                kpi_card("Avg Check",       DashboardState.avg_check,          delta="↑ 3%"),
                kpi_card("Reservations",    DashboardState.reservations_today, delta="↑ 5%"),
                kpi_card("No-Show Rate",    DashboardState.no_show_rate,       delta="↓ 1.2%", positive=False),
                flex_wrap="wrap", gap=SPACE["lg"], margin_bottom=SPACE["2xl"],
            ),
            # Middle row
            rx.hstack(
                # Sparklines
                rx.vstack(
                    rx.text("7-Day Trend", font_family=FONTS["mono"], font_size="0.72rem",
                            color=COLORS["gold"], letter_spacing="0.1em", text_transform="uppercase",
                            margin_bottom=SPACE["md"]),
                    rx.vstack(
                        rx.text("Covers", font_family=FONTS["body"], font_size="0.82rem", color=COLORS["muted"]),
                        mini_bar([210, 185, 260, 300, 142, 0, 0], COLORS["gold"]),
                        rx.hstack(*[rx.text(d, font_family=FONTS["mono"], font_size="0.62rem", color=COLORS["muted"])
                                    for d in ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]], spacing="2"),
                        spacing="1", margin_bottom=SPACE["lg"],
                    ),
                    rx.vstack(
                        rx.text("Revenue ($k)", font_family=FONTS["body"], font_size="0.82rem", color=COLORS["muted"]),
                        mini_bar([142, 128, 181, 204, 98, 0, 0], COLORS["code_green"]),
                        rx.hstack(*[rx.text(d, font_family=FONTS["mono"], font_size="0.62rem", color=COLORS["muted"])
                                    for d in ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]], spacing="2"),
                        spacing="1",
                    ),
                    spacing="0", background=COLORS["surface"],
                    border=f"1px solid {COLORS['surface_2']}", border_radius="14px",
                    padding=SPACE["xl"], flex="1", min_width="240px", align="start",
                ),
                # Kitchen queue
                rx.vstack(
                    rx.hstack(
                        rx.text("Kitchen Queue", font_family=FONTS["mono"], font_size="0.72rem",
                                color=COLORS["gold"], letter_spacing="0.1em", text_transform="uppercase"),
                        rx.box(rx.text("live", font_family=FONTS["mono"], font_size="0.65rem",
                                       color=COLORS["deep"]),
                               background=COLORS["gold"], border_radius="100px", padding="2px 10px"),
                        spacing="3", align="center", width="100%", margin_bottom=SPACE["md"],
                    ),
                    rx.foreach(DashboardState.kitchen_queue, kitchen_ticket),
                    spacing="3", background=COLORS["surface"],
                    border=f"1px solid {COLORS['surface_2']}", border_radius="14px",
                    padding=SPACE["xl"], flex="1", min_width="280px", align="start",
                ),
                # Top dishes
                rx.vstack(
                    rx.text("Top Dishes", font_family=FONTS["mono"], font_size="0.72rem",
                            color=COLORS["gold"], letter_spacing="0.1em", text_transform="uppercase",
                            margin_bottom=SPACE["md"]),
                    rx.foreach(DashboardState.popular, dish_row),
                    spacing="4", background=COLORS["surface"],
                    border=f"1px solid {COLORS['surface_2']}", border_radius="14px",
                    padding=SPACE["xl"], flex="1", min_width="240px", align="start",
                ),
                spacing="5", flex_wrap="wrap", align="start", margin_bottom=SPACE["2xl"],
            ),
            # System health
            rx.box(
                rx.vstack(
                    rx.text("System Health", font_family=FONTS["mono"], font_size="0.72rem",
                            color=COLORS["gold"], letter_spacing="0.1em", text_transform="uppercase",
                            margin_bottom=SPACE["md"]),
                    rx.flex(
                        *[_health_chip(l, s) for l, s in [
                            ("API Server","online"),("Database","online"),("Redis Cache","online"),
                            ("KDS Display","online"),("POS","online"),("Backup","synced"),
                            ("SMS Gateway","online"),("Email","online"),
                        ]],
                        flex_wrap="wrap", gap=SPACE["sm"],
                    ),
                    align="start", width="100%",
                ),
                background=COLORS["surface"], border=f"1px solid {COLORS['surface_2']}",
                border_radius="14px", padding=SPACE["xl"], width="100%",
            ),
            max_width="1200px", margin="0 auto",
            padding=f"120px {SPACE['xl']} {SPACE['4xl']}",
        ),
        footer(),
        background=COLORS["charcoal"], color=COLORS["cream"],
        font_family=FONTS["body"], min_height="100vh",
    )
