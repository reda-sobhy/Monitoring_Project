"""
Application Configuration and Constants
"""

# ======================== THEME & STYLING =========================
DB_NAME = "system_history.db"

# Custom color scheme
COLORS = {
    "primary": "#2B5B84",
    "secondary": "#1E3A5F",
    "accent": "#00D4AA",
    "dark_bg": "#0F1A2A",
    "darker_bg": "#0A1320",
    "card_bg": "#162447",
    "text_primary": "#FFFFFF",
    "text_secondary": "#B0BEC5",
    "success": "#00C853",
    "warning": "#FF9100",
    "error": "#FF5252"
}

# Button styling
BUTTON_STYLE = {
    "width": 260, 
    "height": 55, 
    "corner_radius": 12, 
    "font": ("Arial", 14, "bold"),
    "fg_color": COLORS["secondary"],
    "hover_color": COLORS["primary"],
    "border_color": COLORS["accent"],
    "border_width": 1
}

# Text tags configuration
TEXT_TAGS = {
    "section_title": {"foreground": COLORS["accent"], "font": ("Consolas", 12, "bold")},
    "key": {"foreground": COLORS["text_secondary"], "font": ("Consolas", 11)},
    "value": {"foreground": COLORS["success"], "font": ("Consolas", 11)},
    "divider": {"foreground": COLORS["primary"]},
    "scanning": {"foreground": COLORS["warning"], "font": ("Consolas", 11, "bold")},
    "success": {"foreground": COLORS["success"], "font": ("Consolas", 11, "bold")},
    "warning": {"foreground": COLORS["warning"], "font": ("Consolas", 11, "bold")},
    "error": {"foreground": COLORS["error"], "font": ("Consolas", 11, "bold")},
    "info": {"foreground": COLORS["text_secondary"], "font": ("Consolas", 11)},
    "timestamp": {"foreground": COLORS["accent"], "font": ("Consolas", 10, "bold")},
    "history_data": {"foreground": COLORS["text_primary"], "font": ("Consolas", 10)}
}