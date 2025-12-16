"""
Reusable UI Components
"""

import customtkinter as ctk
from tkinter import scrolledtext
from config.settings import COLORS, BUTTON_STYLE, TEXT_TAGS

def create_header(parent, title, subtitle=None):
    """Create a standardized header frame"""
    header_frame = ctk.CTkFrame(parent, fg_color=COLORS["card_bg"], corner_radius=0, height=120)
    header_frame.pack(fill="x", padx=0, pady=0)
    header_frame.pack_propagate(False)

    # Title
    ctk.CTkLabel(header_frame, text=title, 
                font=("Arial", 32, "bold"), text_color=COLORS["accent"]).pack(pady=(25, 0))
    
    # Subtitle (optional)
    if subtitle:
        ctk.CTkLabel(header_frame, text=subtitle, 
                    font=("Arial", 14), text_color=COLORS["text_secondary"]).pack(pady=(0, 25))
    
    return header_frame

def create_output_text(parent):
    """Create a styled output text area with scrollbar"""
    output_frame = ctk.CTkFrame(parent, fg_color=COLORS["darker_bg"], corner_radius=20)
    output_frame.pack(fill="both", expand=True, padx=15, pady=15)

    # Output header
    output_header = ctk.CTkFrame(output_frame, fg_color=COLORS["card_bg"], corner_radius=15, height=50)
    output_header.pack(fill="x", padx=15, pady=15)
    output_header.pack_propagate(False)
    
    ctk.CTkLabel(output_header, text="📋 System Output", 
                font=("Arial", 16, "bold"), text_color=COLORS["accent"]).pack(pady=15)

    # Output text area
    output = scrolledtext.ScrolledText(output_frame, wrap="word", font=("Consolas", 11), 
                                     bg=COLORS["darker_bg"], fg=COLORS["text_primary"], 
                                     insertbackground=COLORS["accent"], relief="flat", 
                                     borderwidth=0, padx=15, pady=15)
    output.pack(fill="both", expand=True, padx=15, pady=(0, 15))

    # Configure text tags for styling
    for tag_name, tag_config in TEXT_TAGS.items():
        output.tag_configure(tag_name, **tag_config)

    return output

def create_control_button(parent, text, command):
    """Create a standardized control button"""
    return ctk.CTkButton(parent, text=text, command=command, **BUTTON_STYLE)

def display_output(text_widget, title, data):
    """Display formatted output in text widget"""
    text_widget.insert("end", f"\n【 {title} 】\n", "section_title")
    for k, v in data.items():
        text_widget.insert("end", f"  • {k}: ", "key")
        text_widget.insert("end", f"{v}\n", "value")
    text_widget.insert("end", "─" * 70 + "\n", "divider")
    text_widget.see("end")