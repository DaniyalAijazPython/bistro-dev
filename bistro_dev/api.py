"""
FastAPI backend routes — mounted into the Reflex app.

Usage in bistro_dev.py:
    from bistro_dev.api import api_router
    app = rx.App()
    app.api.include_router(api_router, prefix="/api")
"""
from datetime import datetime, date
from typing import Optional
import json

from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, EmailStr

api_router = APIRouter()


# ─── Pydantic request/response schemas ───────────────────────────────────────

class ReservationCreate(BaseModel):
    name: str
    email: str = ""
    phone: str = ""
    date: str
    time: str
    guests: int = 2
    notes: str = ""


class ReservationResponse(BaseModel):
    id: int
    name: str
    date: str
    time: str
    guests: int
    status: str
    created_at: str


class ContactCreate(BaseModel):
    name: str
    email: str
    message: str


class NewsletterCreate(BaseModel):
    email: str


class MenuItemCreate(BaseModel):
    category: str
    name: str
    description: str
    price: float
    tag: str = ""
    allergens: str = ""


class AnalyticsSummary(BaseModel):
    covers_tonight: int
    revenue_mtd: float
    avg_check: float
    reservations_today: int
    no_show_rate: float
    top_dish: str


# ─── Reservation endpoints ───────────────────────────────────────────────────

@api_router.post("/reservations", response_model=ReservationResponse, tags=["Reservations"])
async def create_reservation(payload: ReservationCreate):
    """Create a new reservation and return confirmation."""
    # In production: write to DB, send SMS via Twilio, email via SendGrid
    mock_id = hash(payload.name + payload.date) % 100000
    return ReservationResponse(
        id=abs(mock_id),
        name=payload.name,
        date=payload.date,
        time=payload.time,
        guests=payload.guests,
        status="confirmed",
        created_at=datetime.utcnow().isoformat(),
    )


@api_router.get("/reservations", tags=["Reservations"])
async def list_reservations(
    date: Optional[str] = Query(None, description="Filter by date YYYY-MM-DD"),
    status: Optional[str] = Query(None, description="Filter by status"),
):
    """List reservations (admin endpoint)."""
    # Stub — replace with DB query
    return {
        "reservations": [],
        "total": 0,
        "date": date,
        "status": status,
    }


@api_router.patch("/reservations/{reservation_id}/status", tags=["Reservations"])
async def update_reservation_status(reservation_id: int, status: str):
    """Update reservation status (confirmed / cancelled / seated / no_show)."""
    valid = {"confirmed", "cancelled", "seated", "no_show", "pending"}
    if status not in valid:
        raise HTTPException(status_code=400, detail=f"Invalid status. Choose from: {valid}")
    return {"id": reservation_id, "status": status, "updated_at": datetime.utcnow().isoformat()}


# ─── Menu endpoints ──────────────────────────────────────────────────────────

@api_router.get("/menu", tags=["Menu"])
async def get_menu(category: Optional[str] = None):
    """Return full menu, optionally filtered by category."""
    from bistro_dev.data import MENU
    if category:
        if category not in MENU:
            raise HTTPException(status_code=404, detail=f"Category '{category}' not found.")
        return {category: MENU[category]}
    return MENU


@api_router.post("/menu", tags=["Menu"])
async def create_menu_item(payload: MenuItemCreate):
    """Add a menu item (admin)."""
    return {
        "id": 999,
        "message": "Menu item created",
        "item": payload.dict(),
    }


@api_router.patch("/menu/{item_id}/availability", tags=["Menu"])
async def toggle_availability(item_id: int, available: bool):
    """86 (remove) or restore a menu item."""
    return {
        "id": item_id,
        "available": available,
        "message": "Item available" if available else "Item 86'd",
    }


# ─── Contact / Newsletter ─────────────────────────────────────────────────────

@api_router.post("/contact", tags=["Contact"])
async def submit_contact(payload: ContactCreate):
    """Store contact form message."""
    return {
        "success": True,
        "message": "Message received. We'll reply within 24 hours.",
        "submitted_at": datetime.utcnow().isoformat(),
    }


@api_router.post("/newsletter/subscribe", tags=["Newsletter"])
async def subscribe_newsletter(payload: NewsletterCreate):
    """Subscribe an email to the newsletter."""
    return {
        "success": True,
        "email": payload.email,
        "message": "You're subscribed! Look out for seasonal updates.",
    }


# ─── Analytics ───────────────────────────────────────────────────────────────

@api_router.get("/analytics/summary", response_model=AnalyticsSummary, tags=["Analytics"])
async def analytics_summary():
    """Live analytics snapshot for the dashboard."""
    # Stub — replace with aggregated DB queries + Redis cache
    return AnalyticsSummary(
        covers_tonight=142,
        revenue_mtd=48320.50,
        avg_check=87.40,
        reservations_today=38,
        no_show_rate=4.2,
        top_dish="Pan-Seared Duck Breast",
    )


@api_router.get("/analytics/daily", tags=["Analytics"])
async def analytics_daily(days: int = Query(30, ge=7, le=365)):
    """Return daily metrics for the past N days."""
    import random
    today = date.today()
    result = []
    for i in range(days, 0, -1):
        from datetime import timedelta
        d = today - timedelta(days=i)
        result.append({
            "date": d.isoformat(),
            "covers": random.randint(80, 320),
            "revenue": round(random.uniform(4000, 18000), 2),
            "avg_check": round(random.uniform(65, 110), 2),
            "waste_kg": round(random.uniform(1.5, 8.0), 2),
        })
    return {"days": days, "data": result}


@api_router.get("/analytics/popular-dishes", tags=["Analytics"])
async def popular_dishes():
    """Top selling dishes this week."""
    return {
        "dishes": [
            {"name": "Pan-Seared Duck Breast", "orders": 94, "revenue": 3948.0},
            {"name": "Black Truffle Risotto",  "orders": 78, "revenue": 2964.0},
            {"name": "Dry-Aged Ribeye 250g",   "orders": 61, "revenue": 4148.0},
            {"name": "Grilled Branzino",        "orders": 55, "revenue": 2475.0},
            {"name": "Wagyu Carpaccio",         "orders": 49, "revenue": 1372.0},
        ]
    }


# ─── Kitchen Display ──────────────────────────────────────────────────────────

@api_router.get("/kitchen/queue", tags=["Kitchen"])
async def kitchen_queue():
    """Active orders for the kitchen display system."""
    return {
        "orders": [
            {"table": 4,  "items": ["Duck ×2", "Risotto ×1"], "status": "in_kitchen", "elapsed_min": 8},
            {"table": 7,  "items": ["Ribeye ×1", "Branzino ×1"], "status": "in_kitchen", "elapsed_min": 3},
            {"table": 12, "items": ["Carpaccio ×2", "Soup ×1"], "status": "open",       "elapsed_min": 1},
        ],
        "avg_ticket_min": 18,
        "tickets_open": 3,
    }


@api_router.post("/kitchen/orders/{order_id}/bump", tags=["Kitchen"])
async def bump_order(order_id: int):
    """Mark an order as served (bump from KDS)."""
    return {
        "order_id": order_id,
        "status": "served",
        "bumped_at": datetime.utcnow().isoformat(),
    }


# ── Standalone entrypoint ──────────────────────────────────────────────────────
# Run independently with:
#   uvicorn bistro_dev.api:standalone_app --reload --port 8001
from fastapi import FastAPI as _FastAPI

standalone_app = _FastAPI(title="Bistro Dev API", version="1.0.0")
standalone_app.include_router(api_router, prefix="/api")
