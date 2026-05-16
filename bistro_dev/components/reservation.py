"""Reservation section."""
import reflex as rx
from bistro_dev.styles import COLORS, FONTS, SPACE, INPUT_STYLE
from bistro_dev.state import AppState


def reservation_section() -> rx.Component:
    return rx.box(
        rx.box(
            rx.hstack(
                # Left: copy
                rx.vstack(
                    rx.text(
                        "// book a table",
                        font_family=FONTS["mono"],
                        font_size="0.75rem",
                        color=COLORS["gold"],
                        letter_spacing="0.18em",
                    ),
                    rx.heading(
                        "Join us for dinner.",
                        font_family=FONTS["display"],
                        font_size=["2rem", "2.6rem", "3.2rem"],
                        font_weight="700",
                        color=COLORS["cream"],
                        line_height="1.2",
                        as_="h2",
                    ),
                    rx.box(
                        width="48px", height="2px",
                        background=f"linear-gradient(90deg, {COLORS['gold']}, transparent)",
                    ),
                    rx.text(
                        "Reservations are held for 15 minutes. "
                        "For parties over 8, please call us directly.",
                        font_family=FONTS["body"],
                        font_size="0.95rem",
                        color=COLORS["muted"],
                        line_height="1.7",
                        max_width="360px",
                    ),
                    rx.vstack(
                        _detail_row("📍", "42 Rue du Code, San Francisco"),
                        _detail_row("📞", "+1 (415) 555-0192"),
                        _detail_row("🕐", "Tue–Fri 18:30  |  Sat 18:30  |  Sun Brunch 11:00"),
                        spacing="3",
                        align="start",
                    ),
                    spacing="5",
                    align="start",
                    flex="1",
                    min_width="280px",
                ),
                # Right: form
                rx.box(
                    rx.cond(
                        AppState.reservation_submitted,
                        # Success state
                        rx.vstack(
                            rx.text("🎉", font_size="3rem"),
                            rx.text(
                                "Reservation Confirmed!",
                                font_family=FONTS["display"],
                                font_size="1.5rem",
                                font_weight="700",
                                color=COLORS["cream"],
                            ),
                            rx.text(
                                "We'll send a confirmation to your email. See you soon!",
                                font_family=FONTS["body"],
                                font_size="0.95rem",
                                color=COLORS["muted"],
                                text_align="center",
                            ),
                            rx.button(
                                "Make Another Reservation",
                                on_click=AppState.reset_reservation,
                                background=COLORS["gold"],
                                color=COLORS["deep"],
                                font_family=FONTS["body"],
                                font_weight="600",
                                font_size="0.85rem",
                                padding=f"{SPACE['md']} {SPACE['xl']}",
                                border_radius="6px",
                                border="none",
                                cursor="pointer",
                                margin_top=SPACE["md"],
                            ),
                            spacing="4",
                            align="center",
                            padding=SPACE["2xl"],
                        ),
                        # Form state
                        rx.vstack(
                            rx.text(
                                "Make a Reservation",
                                font_family=FONTS["mono"],
                                font_size="0.8rem",
                                color=COLORS["gold"],
                                letter_spacing="0.1em",
                                text_transform="uppercase",
                            ),
                            # Name
                            _form_field(
                                "Full Name",
                                rx.input(
                                    placeholder="Your name",
                                    value=AppState.reservation_name,
                                    on_change=AppState.set_reservation_name,
                                    **INPUT_STYLE,
                                ),
                            ),
                            # Date + Time row
                            rx.hstack(
                                _form_field(
                                    "Date",
                                    rx.input(
                                        type="date",
                                        value=AppState.reservation_date,
                                        on_change=AppState.set_reservation_date,
                                        **INPUT_STYLE,
                                    ),
                                ),
                                _form_field(
                                    "Time",
                                    rx.select(
                                        ["18:30", "19:00", "19:30", "20:00", "20:30", "21:00", "21:30"],
                                        value=AppState.reservation_time,
                                        on_change=AppState.set_reservation_time,
                                        background=COLORS["surface"],
                                        color=COLORS["cream"],
                                        border=f"1px solid {COLORS['surface_2']}",
                                        border_radius="8px",
                                        font_family=FONTS["body"],
                                        width="100%",
                                        padding=SPACE["md"],
                                    ),
                                ),
                                spacing="3",
                                width="100%",
                            ),
                            # Guests
                            _form_field(
                                "Number of Guests",
                                rx.select(
                                    ["1", "2", "3", "4", "5", "6", "7", "8"],
                                    value=AppState.reservation_guests,
                                    on_change=AppState.set_reservation_guests,
                                    background=COLORS["surface"],
                                    color=COLORS["cream"],
                                    border=f"1px solid {COLORS['surface_2']}",
                                    border_radius="8px",
                                    font_family=FONTS["body"],
                                    width="100%",
                                    padding=SPACE["md"],
                                ),
                            ),
                            # Error
                            rx.cond(
                                AppState.reservation_error != "",
                                rx.text(
                                    AppState.reservation_error,
                                    font_family=FONTS["body"],
                                    font_size="0.85rem",
                                    color=COLORS["red"],
                                ),
                            ),
                            # Submit
                            rx.button(
                                "Confirm Reservation",
                                on_click=AppState.submit_reservation,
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
                                transition="all 0.2s ease",
                                _hover={
                                    "background": COLORS["gold_light"],
                                    "transform": "translateY(-2px)",
                                },
                            ),
                            spacing="4",
                            align="start",
                            width="100%",
                        ),
                    ),
                    background=COLORS["surface"],
                    border=f"1px solid {COLORS['surface_2']}",
                    border_radius="16px",
                    padding=SPACE["xl"],
                    flex="1",
                    min_width="300px",
                    max_width="460px",
                ),
                spacing="9",
                flex_wrap="wrap",
                align="start",
            ),
            max_width="1200px",
            margin="0 auto",
            padding=f"0 {SPACE['xl']}",
        ),
        padding_y=SPACE["4xl"],
        background=COLORS["charcoal"],
        id="reserve",
    )


def _form_field(label: str, input_component: rx.Component) -> rx.Component:
    return rx.vstack(
        rx.text(
            label,
            font_family=FONTS["body"],
            font_size="0.82rem",
            font_weight="500",
            color=COLORS["cream_dim"],
            letter_spacing="0.04em",
        ),
        input_component,
        spacing="1",
        align="start",
        width="100%",
    )


def _detail_row(icon: str, text: str) -> rx.Component:
    return rx.hstack(
        rx.text(icon),
        rx.text(text, font_family=FONTS["body"], font_size="0.88rem", color=COLORS["muted"]),
        align="center",
        spacing="2",
    )
