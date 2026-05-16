"""Bistro Dev — Main Application Entry Point."""
import reflex as rx
from bistro_dev.styles import BASE_STYLE, COLORS, FONTS
from bistro_dev.state import AppState

from bistro_dev.components.navbar import navbar
from bistro_dev.components.hero import hero
from bistro_dev.components.features import live_ticker, newsletter_section, code_banner
from bistro_dev.components.restaurant import restaurant_section
from bistro_dev.components.menu import menu_section
from bistro_dev.components.reservation import reservation_section
from bistro_dev.components.portfolio import portfolio_section
from bistro_dev.components.contact import contact_section
from bistro_dev.components.footer import footer
from bistro_dev.components.scroll_top import scroll_to_top_button

# Additional pages
from bistro_dev.pages.dashboard import dashboard
from bistro_dev.pages.chef import chef_page
from bistro_dev.pages.kds import kds_page

# API router
from bistro_dev.api import api_router

FONTS_URL = (
    "https://fonts.googleapis.com/css2?"
    "family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400;1,700"
    "&family=DM+Sans:wght@300;400;500;600;700"
    "&family=JetBrains+Mono:wght@400;500;600"
    "&display=swap"
)


def index() -> rx.Component:
    return rx.box(
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", crossorigin=""),
        rx.el.link(rel="stylesheet", href=FONTS_URL),
        navbar(),
        hero(),
        live_ticker(),
        restaurant_section(),
        menu_section(),
        reservation_section(),
        code_banner(),
        portfolio_section(),
        newsletter_section(),
        contact_section(),
        footer(),
        scroll_to_top_button(),
        background=COLORS["charcoal"],
        color=COLORS["cream"],
        font_family=FONTS["body"],
        min_height="100vh",
        overflow_x="hidden",
    )


app = rx.App(
    style=BASE_STYLE,
    stylesheets=[FONTS_URL],
)

# ── Pages ──────────────────────────────────────────────────────────────────────
app.add_page(index,     route="/",          title="Bistro Dev — Where Code Meets Cuisine")
app.add_page(chef_page, route="/chef",      title="Chef's Table — Bistro Dev")
app.add_page(dashboard, route="/dashboard", title="Dashboard — Bistro Dev")
app.add_page(kds_page,  route="/kds",       title="Kitchen Display — Bistro Dev")

# ── API ────────────────────────────────────────────────────────────────────────
# Mount the FastAPI router — compatible with all current Reflex versions.
# Reflex exposes its internal FastAPI instance at app.api (older) or
# constructs it lazily; we try both and fall back gracefully.
def _mount_api():
    targets = []
    # Try the public attribute first
    if hasattr(app, "api") and app.api is not None:
        targets.append(app.api)
    # Try the private backing attribute
    if hasattr(app, "_api") and app._api is not None:
        targets.append(app._api)
    for target in targets:
        if hasattr(target, "include_router"):
            target.include_router(api_router, prefix="/api")
            return
    # Nothing found — log a warning; routes are still accessible via
    # a separate uvicorn process if needed.
    import warnings
    warnings.warn(
        "Could not mount API router onto Reflex app. "
        "Run the API standalone with: uvicorn bistro_dev.api:standalone_app --port 8001",
        stacklevel=1,
    )

_mount_api()
