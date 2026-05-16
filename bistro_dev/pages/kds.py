"""Kitchen Display System (KDS) — /kds."""
import reflex as rx
from pydantic import BaseModel
from bistro_dev.styles import COLORS, FONTS, SPACE


class KDSTicket(BaseModel):
    id: int
    table: int
    server: str
    items: str
    status: str
    elapsed: int
    priority: bool


class KDSState(rx.State):
    tickets: list[KDSTicket] = [
        KDSTicket(id=1, table=4,  server="Marie", items="Duck ×2 · Risotto ×1",          status="in_kitchen", elapsed=8,  priority=False),
        KDSTicket(id=2, table=7,  server="Luca",  items="Ribeye ×1 · Branzino ×1",       status="in_kitchen", elapsed=3,  priority=False),
        KDSTicket(id=3, table=2,  server="Sarah", items="Wagyu ×2 · Soup ×1",            status="open",       elapsed=1,  priority=True),
        KDSTicket(id=4, table=10, server="Tom",   items="Duck ×1 · Tartine ×1 · Soup ×2",status="open",       elapsed=0,  priority=False),
    ]
    avg_ticket_min: int = 18
    covers_tonight: int = 142

    def bump_ticket(self, ticket_id: int):
        self.tickets = [t for t in self.tickets if t.id != ticket_id]

    def mark_priority(self, ticket_id: int):
        self.tickets = [
            KDSTicket(
                id=t.id, table=t.table, server=t.server,
                items=t.items, status=t.status, elapsed=t.elapsed,
                priority=not t.priority if t.id == ticket_id else t.priority,
            )
            for t in self.tickets
        ]


def kds_ticket(ticket: KDSTicket) -> rx.Component:
    return rx.box(
        rx.vstack(
            # Header row
            rx.hstack(
                rx.hstack(
                    rx.box(
                        rx.text(
                            "T", ticket["table"],
                            font_family=FONTS["mono"], font_size="1.3rem",
                            font_weight="700", color=COLORS["deep"],
                        ),
                        background=rx.cond(
                            ticket["status"] == "in_kitchen",
                            COLORS["gold"], COLORS["code_blue"],
                        ),
                        border_radius="8px",
                        padding=f"4px {SPACE['md']}",
                    ),
                    rx.cond(
                        ticket["priority"],
                        rx.text("⚡ PRIORITY", font_family=FONTS["mono"],
                                font_size="0.65rem", color=COLORS["red"]),
                    ),
                    spacing="2", align="center",
                ),
                rx.vstack(
                    rx.text(
                        ticket["elapsed"], " min",
                        font_family=FONTS["mono"], font_size="1rem",
                        font_weight="700",
                        color=rx.cond(ticket["elapsed"] > 20, COLORS["red"], COLORS["cream"]),
                    ),
                    rx.text(ticket["server"], font_family=FONTS["body"],
                            font_size="0.7rem", color=COLORS["muted"]),
                    spacing="0", align="end",
                ),
                justify="between", width="100%",
            ),
            rx.box(width="100%", height="1px", background=COLORS["surface_2"]),
            # Items
            rx.text(
                ticket["items"],
                font_family=FONTS["body"], font_size="0.92rem",
                color=COLORS["cream_dim"], line_height="1.6",
            ),
            rx.box(width="100%", height="1px", background=COLORS["surface_2"]),
            # Actions
            rx.hstack(
                rx.button(
                    "⚡ Priority",
                    on_click=KDSState.mark_priority(ticket["id"]),
                    background="transparent", color=COLORS["muted"],
                    font_family=FONTS["mono"], font_size="0.72rem",
                    border=f"1px solid {COLORS['surface_2']}",
                    border_radius="5px", padding=f"4px {SPACE['md']}",
                    cursor="pointer",
                    _hover={"border_color": COLORS["red"], "color": COLORS["red"]},
                ),
                rx.button(
                    "✓ Bump",
                    on_click=KDSState.bump_ticket(ticket["id"]),
                    background=COLORS["code_green"], color=COLORS["deep"],
                    font_family=FONTS["mono"], font_size="0.78rem",
                    font_weight="700", border="none",
                    border_radius="5px", padding=f"6px {SPACE['lg']}",
                    cursor="pointer", flex="1",
                    _hover={"opacity": "0.85"},
                ),
                spacing="2", width="100%",
            ),
            spacing="3", width="100%",
        ),
        background=COLORS["surface"],
        border=rx.cond(
            ticket["elapsed"] > 20,
            f"2px solid {COLORS['red']}80",
            f"2px solid {COLORS['surface_2']}",
        ),
        border_radius="12px",
        padding=SPACE["lg"],
        min_width="260px", max_width="320px", flex="1",
    )


def _stat(label: str, value: str) -> rx.Component:
    return rx.vstack(
        rx.text(value, font_family=FONTS["mono"], font_size="1rem",
                font_weight="700", color=COLORS["gold"]),
        rx.text(label, font_family=FONTS["body"], font_size="0.65rem", color=COLORS["muted"]),
        spacing="0", align="center",
    )


def kds_page() -> rx.Component:
    return rx.box(
        rx.el.link(rel="stylesheet", href=(
            "https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600;700"
            "&family=JetBrains+Mono:wght@400;600;700&display=swap"
        )),
        # Top bar
        rx.hstack(
            rx.hstack(
                rx.text("🍳", font_size="1.2rem"),
                rx.text("Kitchen Display", font_family=FONTS["mono"],
                        font_size="1rem", font_weight="700",
                        color=COLORS["cream"], letter_spacing="0.06em"),
                spacing="2", align="center",
            ),
            rx.hstack(
                _stat("Open", KDSState.tickets.length().to_string()),
                _stat("Avg Ticket", KDSState.avg_ticket_min.to_string() + "m"),
                _stat("Covers", KDSState.covers_tonight.to_string()),
                spacing="5",
            ),
            rx.box(
                rx.text("● LIVE", font_family=FONTS["mono"], font_size="0.7rem",
                        color=COLORS["code_green"], letter_spacing="0.15em"),
                background=f"{COLORS['code_green']}15",
                border=f"1px solid {COLORS['code_green']}40",
                border_radius="4px", padding="4px 12px",
            ),
            justify="between", align="center", width="100%",
            padding=f"{SPACE['md']} {SPACE['xl']}",
            background=COLORS["deep"],
            border_bottom=f"2px solid {COLORS['surface_2']}",
        ),
        # Board
        rx.box(
            rx.cond(
                KDSState.tickets.length() == 0,
                rx.vstack(
                    rx.text("✅", font_size="3rem"),
                    rx.text("All clear — kitchen is clean.",
                            font_family=FONTS["display"], font_size="1.5rem",
                            color=COLORS["code_green"], font_style="italic"),
                    spacing="4", align="center",
                    padding=SPACE["4xl"], width="100%",
                ),
                rx.flex(
                    rx.foreach(KDSState.tickets, kds_ticket),
                    flex_wrap="wrap", gap=SPACE["lg"], align="start",
                ),
            ),
            padding=SPACE["xl"],
            min_height="calc(100vh - 64px)",
        ),
        background=COLORS["charcoal"], color=COLORS["cream"],
        font_family=FONTS["body"], min_height="100vh",
    )
