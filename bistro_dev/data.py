"""Static data for the Bistro Dev website."""

# ─── Restaurant Menu ──────────────────────────────────────────────────────────

MENU = {
    "starters": [
        {
            "name": "Burrata & Heirloom Tomato",
            "description": "Creamy burrata, vine-ripened heirlooms, aged balsamic, micro basil",
            "price": "$18",
            "tag": "vegetarian",
        },
        {
            "name": "Smoked Salmon Tartine",
            "description": "House-cured salmon, crème fraîche, pickled shallots, rye crisps",
            "price": "$22",
            "tag": None,
        },
        {
            "name": "Wagyu Beef Carpaccio",
            "description": "Paper-thin wagyu, truffle aioli, shaved parmesan, capers",
            "price": "$28",
            "tag": "chef's pick",
        },
        {
            "name": "Roasted Cauliflower Soup",
            "description": "Velvety cauliflower, hazelnut oil, smoked paprika, chives",
            "price": "$14",
            "tag": "vegan",
        },
    ],
    "mains": [
        {
            "name": "Pan-Seared Duck Breast",
            "description": "Magret duck, cherry gastrique, celeriac purée, wilted spinach",
            "price": "$42",
            "tag": "chef's pick",
        },
        {
            "name": "Black Truffle Risotto",
            "description": "Carnaroli rice, aged parmigiano, black truffle, microgreens",
            "price": "$38",
            "tag": "vegetarian",
        },
        {
            "name": "Grilled Branzino",
            "description": "Mediterranean sea bass, lemon-caper butter, fennel salad, fingerling potatoes",
            "price": "$45",
            "tag": None,
        },
        {
            "name": "Dry-Aged Ribeye 250g",
            "description": "45-day dry-aged, herb butter, bone marrow jus, hand-cut fries",
            "price": "$68",
            "tag": None,
        },
    ],
    "desserts": [
        {
            "name": "Valrhona Chocolate Fondant",
            "description": "Warm dark chocolate heart, vanilla bean ice cream, hazelnut praline",
            "price": "$16",
            "tag": "vegetarian",
        },
        {
            "name": "Crème Brûlée",
            "description": "Classic vanilla custard, caramelised sugar, seasonal berries",
            "price": "$13",
            "tag": "vegetarian",
        },
        {
            "name": "Tarte Tatin",
            "description": "Caramelised apple, buttery pastry, Calvados crème fraîche",
            "price": "$15",
            "tag": "chef's pick",
        },
    ],
}

# ─── Restaurant Info ──────────────────────────────────────────────────────────

RESTAURANT = {
    "name": "Bistro Dev",
    "tagline": "Where code meets cuisine.",
    "address": "42 Rue du Code, San Francisco, CA 94102",
    "phone": "+1 (415) 555-0192",
    "email": "hello@bistrodev.co",
    "hours": {
        "Tuesday – Friday": "12:00 – 14:30 / 18:30 – 22:30",
        "Saturday": "18:30 – 23:00",
        "Sunday": "11:00 – 15:00 (brunch)",
        "Monday": "Closed",
    },
    "story": (
        "Bistro Dev was born from a single, stubborn idea: that a restaurant should be "
        "as carefully crafted as elegant software. Every dish is a function — composable, "
        "purposeful, testable. Every service, a seamless API call. We obsess over provenance, "
        "precision, and the poetry of a plate done right."
    ),
}

# ─── Developer Portfolio ──────────────────────────────────────────────────────

DEVELOPER = {
    "name": "Alex Moreau",
    "title": "Full Stack Developer & Head of Digital",
    "bio": (
        "I architect the digital experience behind Bistro Dev — from the reservation system "
        "to the kitchen display, real-time inventory, and the app you're browsing right now. "
        "10+ years building production systems that handle real traffic, real data, and real people."
    ),
    "stack": [
        {"label": "Python / FastAPI", "icon": "🐍", "level": 99},
        {"label": "MongoDB", "icon": "🍃", "level": 92},
        {"label": "Reflex", "icon": "⚡", "level": 97},
        {"label": "MySQL", "icon": "🐬", "level": 86},
        {"label": "FastApi", "icon": "🚀", "level": 75},
        {"label": "TypeScript", "icon": "🔷", "level": 88},
    ],
}

PROJECTS = [
    {
        "title": "Bistro POS System",
        "description": (
            "Real-time point-of-sale and kitchen display system built with FastAPI, "
            "WebSockets, and React. Handles 300+ covers per night with sub-100ms latency."
        ),
        "tags": ["FastAPI", "React", "WebSockets", "MySQL"],
        "emoji": "🍽️",
        "link": "#",
    },
    {
        "title": "Smart Inventory Engine",
        "description": (
            "ML-driven inventory forecasting that reduced food waste by 34%. "
            "Integrates with supplier APIs and generates weekly procurement orders automatically."
        ),
        "tags": ["Python", "scikit-learn", "Celery", "Redis"],
        "emoji": "📦",
        "link": "#",
    },
    {
        "title": "Reservation & CRM Platform",
        "description": (
            "Custom booking engine with guest preference tracking, SMS notifications, "
            "and a sommelier pairing recommender powered by a fine-tuned LLM."
        ),
        "tags": ["Reflex", "FastAPI", "Twilio", "OpenAI"],
        "emoji": "📅",
        "link": "#",
    },
    {
        "title": "Analytics Dashboard",
        "description": (
            "Live revenue, cover count, and staff performance metrics. "
            "Built with Reflex and Plotly, updated via SSE every 30 seconds."
        ),
        "tags": ["Reflex", "Plotly", "SQLAlchemy", "SSE"],
        "emoji": "📊",
        "link": "#",
    },
]

TESTIMONIALS = [
    {
        "quote": "The reservation system Alex built cut no-shows by 40%. It just works — every time.",
        "author": "Sophie Laurent",
        "role": "Restaurant Manager",
    },
    {
        "quote": "Shipping features at bistro speed means lunch menu changes are live before service. Remarkable.",
        "author": "Chef Éric Blanc",
        "role": "Head Chef",
    },
    {
        "quote": "I've worked with many agencies. Alex's code is the cleanest I've reviewed in a decade.",
        "author": "Miriam Cohen",
        "role": "CTO, Resto Group",
    },
]
