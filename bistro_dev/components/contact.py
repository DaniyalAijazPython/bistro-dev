"""Contact section."""
import reflex as rx
from bistro_dev.styles import COLORS, FONTS, SPACE, INPUT_STYLE
from bistro_dev.state import AppState


def contact_section() -> rx.Component:
    return rx.box(
        rx.box(
            rx.hstack(
                # Left: copy
                rx.vstack(
                    rx.text(
                        "// get in touch",
                        font_family=FONTS["mono"],
                        font_size="0.75rem",
                        color=COLORS["gold"],
                        letter_spacing="0.18em",
                    ),
                    rx.heading(
                        "Let's build something together.",
                        font_family=FONTS["display"],
                        font_size=["1.8rem", "2.4rem", "3rem"],
                        font_weight="700",
                        color=COLORS["cream"],
                        line_height="1.2",
                        as_="h2",
                        max_width="400px",
                    ),
                    rx.box(
                        width="48px", height="2px",
                        background=f"linear-gradient(90deg, {COLORS['gold']}, transparent)",
                    ),
                    rx.text(
                        "Whether you're looking to hire a full stack developer, "
                        "collaborate on a project, or just want to know what we're cooking — "
                        "drop me a line.",
                        font_family=FONTS["body"],
                        font_size="0.95rem",
                        color=COLORS["muted"],
                        line_height="1.75",
                        max_width="380px",
                    ),
                    # Contact cards
                    rx.vstack(
                        _contact_card("✉️", "Email", "hello@bistrodev.co", "mailto:hello@bistrodev.co"),
                        _contact_card("📞", "Phone", "+1 (415) 555-0192", "tel:+14155550192"),
                        _contact_card("💼", "LinkedIn", "linkedin.com/in/alexmoreau", "https://linkedin.com"),
                        _contact_card("🐙", "GitHub", "github.com/alexmoreau", "https://github.com"),
                        spacing="3",
                        align="start",
                        width="100%",
                    ),
                    spacing="5",
                    align="start",
                    flex="1",
                    min_width="280px",
                ),
                # Right: form
                rx.box(
                    rx.cond(
                        AppState.contact_submitted,
                        # Success
                        rx.vstack(
                            rx.text("✅", font_size="3rem"),
                            rx.text(
                                "Message Sent!",
                                font_family=FONTS["display"],
                                font_size="1.6rem",
                                font_weight="700",
                                color=COLORS["cream"],
                            ),
                            rx.text(
                                "Thanks for reaching out. I'll get back to you within 24 hours.",
                                font_family=FONTS["body"],
                                font_size="0.95rem",
                                color=COLORS["muted"],
                                text_align="center",
                                line_height="1.6",
                            ),
                            spacing="4",
                            align="center",
                            padding=SPACE["2xl"],
                        ),
                        # Form
                        rx.vstack(
                            rx.text(
                                "Send a Message",
                                font_family=FONTS["mono"],
                                font_size="0.8rem",
                                color=COLORS["gold"],
                                letter_spacing="0.1em",
                                text_transform="uppercase",
                            ),
                            _form_field(
                                "Your Name",
                                rx.input(
                                    placeholder="Alex Smith",
                                    value=AppState.contact_name,
                                    on_change=AppState.set_contact_name,
                                    **INPUT_STYLE,
                                ),
                            ),
                            _form_field(
                                "Email Address",
                                rx.input(
                                    placeholder="alex@example.com",
                                    type="email",
                                    value=AppState.contact_email,
                                    on_change=AppState.set_contact_email,
                                    **INPUT_STYLE,
                                ),
                            ),
                            _form_field(
                                "Message",
                                rx.text_area(
                                    placeholder="Tell me about your project or say hi...",
                                    value=AppState.contact_message,
                                    on_change=AppState.set_contact_message,
                                    rows="5",
                                    background=COLORS["surface"],
                                    border=f"1px solid {COLORS['surface_2']}",
                                    border_radius="8px",
                                    color=COLORS["cream"],
                                    font_family=FONTS["body"],
                                    font_size="5rem",
                                    padding=f"{SPACE['md']} {SPACE['lg']}",
                                    width="100%",
                                    resize="vertical",
                                    outline="none",
                                    _focus={
                                        "border_color": COLORS["gold"],
                                        "box_shadow": f"0 0 0 3px {COLORS['gold_dim']}40",
                                    },
                                    _placeholder={"color": COLORS["muted"]},
                                ),
                            ),
                            rx.cond(
                                AppState.contact_error != "",
                                rx.text(
                                    AppState.contact_error,
                                    font_family=FONTS["body"],
                                    font_size="0.85rem",
                                    color=COLORS["red"],
                                ),
                            ),
                            rx.button(
                                "Send Message →",
                                on_click=AppState.submit_contact,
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
                                    "box_shadow": f"0 8px 32px {COLORS['gold']}40",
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
                    max_width="480px",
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
        id="contact",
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


def _contact_card(icon: str, label: str, value: str, href: str) -> rx.Component:
    return rx.link(
        rx.hstack(
            rx.box(
                rx.text(icon, font_size="1rem"),
                background=f"{COLORS['gold']}18",
                border=f"1px solid {COLORS['gold_dim']}",
                border_radius="8px",
                padding="8px",
                width="36px",
                height="36px",
                display="flex",
                align_items="center",
                justify_content="center",
            ),
            rx.vstack(
                rx.text(
                    label,
                    font_family=FONTS["body"],
                    font_size="0.72rem",
                    color=COLORS["muted"],
                    letter_spacing="0.06em",
                    text_transform="uppercase",
                ),
                rx.text(
                    value,
                    font_family=FONTS["mono"],
                    font_size="0.82rem",
                    color=COLORS["cream_dim"],
                ),
                spacing="0",
                align="start",
            ),
            spacing="3",
            align="center",
        ),
        href=href,
        text_decoration="none",
        _hover={"opacity": "0.8"},
        transition="opacity 0.2s",
    )
