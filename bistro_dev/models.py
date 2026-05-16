"""Database models for Bistro Dev."""
import reflex as rx
from datetime import datetime
from typing import Optional
from sqlmodel import Field


class Reservation(rx.Model, table=True):
    """Guest reservation model."""
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str = ""
    phone: str = ""
    date: str
    time: str
    guests: int = 2
    notes: str = ""
    status: str = "pending"   # pending | confirmed | cancelled | seated
    created_at: str = Field(default_factory=lambda: datetime.utcnow().isoformat())


class GuestProfile(rx.Model, table=True):
    """Guest CRM profile."""
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str
    phone: str = ""
    visit_count: int = 0
    dietary_notes: str = ""
    preferred_table: str = ""
    wine_preference: str = ""
    birthday: str = ""
    last_visit: str = ""
    vip: bool = False


class MenuItem(rx.Model, table=True):
    """Live menu item (editable from dashboard)."""
    id: Optional[int] = Field(default=None, primary_key=True)
    category: str          # starters | mains | desserts | drinks
    name: str
    description: str
    price: float
    tag: str = ""          # vegetarian | vegan | chef's pick
    available: bool = True
    allergens: str = ""
    created_at: str = Field(default_factory=lambda: datetime.utcnow().isoformat())


class Order(rx.Model, table=True):
    """POS order."""
    id: Optional[int] = Field(default=None, primary_key=True)
    table_number: int
    server: str = ""
    items: str = "[]"      # JSON list of item IDs + quantities
    status: str = "open"   # open | in_kitchen | served | paid
    total: float = 0.0
    covers: int = 1
    created_at: str = Field(default_factory=lambda: datetime.utcnow().isoformat())
    closed_at: str = ""


class DailyMetric(rx.Model, table=True):
    """Nightly aggregated metrics for analytics."""
    id: Optional[int] = Field(default=None, primary_key=True)
    date: str              # ISO date string YYYY-MM-DD
    covers: int = 0
    revenue: float = 0.0
    avg_check: float = 0.0
    no_shows: int = 0
    waste_kg: float = 0.0
    top_dish: str = ""


class NewsletterSubscriber(rx.Model, table=True):
    """Email newsletter subscriber."""
    id: Optional[int] = Field(default=None, primary_key=True)
    email: str
    subscribed_at: str = Field(default_factory=lambda: datetime.utcnow().isoformat())
    active: bool = True


class ContactMessage(rx.Model, table=True):
    """Contact form submission."""
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    email: str
    message: str
    read: bool = False
    replied: bool = False
    created_at: str = Field(default_factory=lambda: datetime.utcnow().isoformat())
