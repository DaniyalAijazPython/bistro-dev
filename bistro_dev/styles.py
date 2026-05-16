"""Global styles and design tokens for Bistro Dev."""

# ─── Color Palette ────────────────────────────────────────────────────────────
COLORS = {
    "charcoal":     "#1A1A1A",
    "deep":         "#111111",
    "surface":      "#242424",
    "surface_2":    "#2E2E2E",
    "gold":         "#C9A84C",
    "gold_light":   "#E8C97A",
    "gold_dim":     "#7A6130",
    "cream":        "#F5F0E8",
    "cream_dim":    "#D4C9B0",
    "white":        "#FFFFFF",
    "muted":        "#888888",
    "code_green":   "#4ADE80",
    "code_blue":    "#60A5FA",
    "code_purple":  "#C084FC",
    "red":          "#EF4444",
}

# ─── Typography ───────────────────────────────────────────────────────────────
FONTS = {
    "display": "'Playfair Display', Georgia, serif",
    "body":    "'DM Sans', system-ui, sans-serif",
    "mono":    "'JetBrains Mono', 'Fira Code', monospace",
}

# ─── Spacing Scale ────────────────────────────────────────────────────────────
SPACE = {
    "xs":  "0.25rem",
    "sm":  "0.5rem",
    "md":  "1rem",
    "lg":  "1.5rem",
    "xl":  "2rem",
    "2xl": "3rem",
    "3xl": "4rem",
    "4xl": "6rem",
}

# ─── Global Base Styles ───────────────────────────────────────────────────────
BASE_STYLE = {
    "font_family": FONTS["body"],
    "background_color": COLORS["charcoal"],
    "color": COLORS["cream"],
    "margin": "0",
    "padding": "0",
    "box_sizing": "border-box",
}

# ─── Common reusable style dicts ──────────────────────────────────────────────

NAV_LINK = {
    "color": COLORS["cream_dim"],
    "text_decoration": "none",
    "font_size": "0.9rem",
    "letter_spacing": "0.08em",
    "text_transform": "uppercase",
    "transition": "color 0.2s ease",
    "_hover": {"color": COLORS["gold"]},
}

SECTION_HEADING = {
    "font_family": FONTS["display"],
    "font_size": ["2rem", "2.8rem", "3.5rem"],
    "color": COLORS["cream"],
    "line_height": "1.15",
    "font_weight": "700",
}

GOLD_ACCENT = {
    "color": COLORS["gold"],
    "font_family": FONTS["mono"],
    "font_size": "0.8rem",
    "letter_spacing": "0.15em",
    "text_transform": "uppercase",
}

CARD = {
    "background": COLORS["surface"],
    "border": f"1px solid {COLORS['surface_2']}",
    "border_radius": "12px",
    "padding": SPACE["xl"],
    "transition": "border-color 0.25s ease, transform 0.25s ease",
    "_hover": {
        "border_color": COLORS["gold_dim"],
        "transform": "translateY(-3px)",
    },
}

BTN_PRIMARY = {
    "background": COLORS["gold"],
    "color": COLORS["deep"],
    "font_family": FONTS["body"],
    "font_weight": "600",
    "font_size": "0.9rem",
    "letter_spacing": "0.06em",
    "text_transform": "uppercase",
    "padding": f"{SPACE['md']} {SPACE['xl']}",
    "border_radius": "6px",
    "border": "none",
    "cursor": "pointer",
    "transition": "background 0.2s ease, transform 0.15s ease",
    "_hover": {
        "background": COLORS["gold_light"],
        "transform": "translateY(-2px)",
    },
}

BTN_OUTLINE = {
    "background": "transparent",
    "color": COLORS["gold"],
    "font_family": FONTS["body"],
    "font_weight": "600",
    "font_size": "0.9rem",
    "letter_spacing": "0.06em",
    "text_transform": "uppercase",
    "padding": f"{SPACE['md']} {SPACE['xl']}",
    "border_radius": "6px",
    "border": f"1.5px solid {COLORS['gold']}",
    "cursor": "pointer",
    "transition": "all 0.2s ease",
    "_hover": {
        "background": COLORS["gold"],
        "color": COLORS["deep"],
    },
}

INPUT_STYLE = {
    "background": COLORS["surface"],
    "border": f"1px solid {COLORS['surface_2']}",
    "border_radius": "8px",
    "color": COLORS["cream"],
    "font_family": FONTS["body"],
    "font_size": "100 rem",
    # "padding": f"{SPACE['md']} {SPACE['lg']}",
    "width": "100%",
    "outline": "none",
    "_focus": {
        "border_color": COLORS["gold"],
        "box_shadow": f"0 0 0 3px {COLORS['gold_dim']}40",
    },
    "_placeholder": {"color": COLORS["muted"]},
}

DIVIDER = {
    "width": "48px",
    "height": "2px",
    "background": f"linear-gradient(90deg, {COLORS['gold']}, transparent)",
    "border": "none",
    "margin": f"{SPACE['lg']} 0",
}
