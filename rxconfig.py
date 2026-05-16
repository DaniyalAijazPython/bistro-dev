import reflex as rx

config = rx.Config(
    app_name="bistro_dev",
    tailwind={
        "theme": {
            "extend": {
                "fontFamily": {
                    "display": ["'Playfair Display'", "serif"],
                    "body": ["'DM Sans'", "sans-serif"],
                    "mono": ["'JetBrains Mono'", "monospace"],
                }
            }
        },
        "plugins": [],
    },
)
