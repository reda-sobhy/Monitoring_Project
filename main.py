#!/usr/bin/env python3
"""
SystemGuard Pro - Main Entry Point
Advanced System Monitoring & Diagnostics Tool
"""

from database.db_manager import init_db
from ui.main_window import main_ui

if __name__ == "__main__":
    init_db()
    main_ui()