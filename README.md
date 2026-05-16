# 🍽️ Bistro Dev

> **Where Code Meets Cuisine** — A full-stack restaurant website built entirely with [Python Reflex](https://reflex.dev).

---

## ✨ Features

| Section | What's inside |
|---|---|
| **Hero** | Cinematic landing with animated headline, CTA buttons, and live stats strip |
| **Live Ticker** | Scrolling marquee of announcements built with CSS keyframe animation |
| **Restaurant** | Story, opening hours, atmosphere tags, contact details |
| **Menu** | Interactive tabbed menu (Starters / Mains / Desserts) with dietary tags |
| **Reservation** | Full booking form with validation and success state |
| **Code Banner** | Decorative tech stack showcase with a live Reflex snippet |
| **Portfolio** | Developer bio, animated skill bars, project cards, testimonials |
| **Newsletter** | Email signup with inline validation |
| **Contact** | Contact form + direct links (email, phone, LinkedIn, GitHub) |
| **Footer** | Navigation, stack credits, copyright |
| **Scroll-to-top** | Floating gold button fixed to bottom-right |

---

## 🗂️ Project Structure

```
bistro_dev/
├── rxconfig.py                 # Reflex config
├── requirements.txt
└── bistro_dev/
    ├── __init__.py
    ├── bistro_dev.py           # App entry point & page assembly
    ├── state.py                # Global AppState (nav, forms)
    ├── styles.py               # Design tokens (colors, fonts, spacing)
    ├── data.py                 # Static content (menu, projects, etc.)
    └── components/
        ├── __init__.py
        ├── navbar.py           # Fixed nav with mobile hamburger menu
        ├── hero.py             # Full-screen hero section
        ├── features.py         # Live ticker, newsletter, code banner
        ├── restaurant.py       # About / story / hours
        ├── menu.py             # Interactive tabbed menu
        ├── reservation.py      # Booking form
        ├── portfolio.py        # Dev portfolio, skills, projects
        ├── contact.py          # Contact form
        ├── footer.py           # Site footer
        └── scroll_top.py       # Floating scroll-to-top button
```

---

## 🚀 Getting Started

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Initialise Reflex (first run only)

```bash
reflex init
```

### 3. Run in development mode

```bash
reflex run
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

### 4. Build for production

```bash
reflex export
```

---

## 🎨 Design System

| Token | Value |
|---|---|
| Primary font | Playfair Display (display/headings) |
| Body font | DM Sans |
| Mono font | JetBrains Mono |
| Background | `#1A1A1A` Charcoal |
| Accent | `#C9A84C` Gold |
| Surface | `#242424` |

---

## 🛠️ Tech Stack

- **[Python Reflex](https://reflex.dev)** — Full-stack Python web framework
- **FastAPI** — Backend API layer (extend as needed)
- **PostgreSQL** — Primary database
- **Redis** — Caching & session management
- **Docker** — Containerisation

---

## 📋 Extending the Project

### Add a new page

```python
# bistro_dev/bistro_dev.py
app.add_page(chef_page, route="/chef", title="Meet the Chef — Bistro Dev")
```

### Add a database model

```python
# bistro_dev/models.py
import reflex as rx

class Reservation(rx.Model, table=True):
    name: str
    date: str
    time: str
    guests: int
```

### Connect a real database

```python
# rxconfig.py
config = rx.Config(
    app_name="bistro_dev",
    db_url="postgresql://user:password@localhost/bistro_dev",
)
```

---

## 📄 License

MIT — free to use and build upon.

---

*Crafted with ❤️ & ☕ in San Francisco.*
