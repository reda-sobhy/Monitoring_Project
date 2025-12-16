"""
Main Application Window and UI Setup
"""

import customtkinter as ctk
from tkinter import scrolledtext, simpledialog
import threading
from datetime import datetime

from config.settings import COLORS
from database.db_manager import store_in_db, fetch_history
from monitoring.local_monitor import get_all_local_info
from monitoring.remote_monitor import get_remote_info
from monitoring.performance import run_stress_test_async
from ui.components import (
    create_header, create_output_text, create_control_button, display_output
)
from .graphs import start_dynamic_graphs

# Set theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

class SystemGuardApp:
    def __init__(self):
        self.app = ctk.CTk()
        self.setup_ui()
        
    def setup_ui(self):
        """Setup the main user interface"""
        self.app.title("⚙️ SystemGuard Pro - Advanced Monitoring Dashboard")
        self.app.geometry("1200x800")
        self.app.configure(fg_color=COLORS["dark_bg"])
        self.app.minsize(1100, 700)

        # Main container
        main_container = ctk.CTkFrame(self.app, fg_color=COLORS["dark_bg"], corner_radius=0)
        main_container.pack(fill="both", expand=True)

        # Header
        create_header(main_container, "🛡️ SystemGuard Pro", "Advanced System Monitoring & Diagnostics")

        # Content area
        content_frame = ctk.CTkFrame(main_container, fg_color=COLORS["dark_bg"])
        content_frame.pack(fill="both", expand=True, padx=20, pady=20)

        # Setup control panel and output area
        self.setup_control_panel(content_frame)
        self.setup_output_area(content_frame)
        self.setup_status_bar()

    def setup_control_panel(self, parent):
        """Setup the control panel with buttons"""
        self.control_frame = ctk.CTkFrame(parent, fg_color=COLORS["card_bg"], corner_radius=20, width=300)
        self.control_frame.pack(side="left", fill="y", padx=(0, 15))
        self.control_frame.pack_propagate(False)

        ctk.CTkLabel(self.control_frame, text="Dashboard Controls", 
                    font=("Arial", 18, "bold"), text_color=COLORS["accent"]).pack(pady=25)

        # Control buttons
        controls = [
            ("🖥️ Local Monitoring", self.local_monitoring),
            ("🌐 Remote Monitoring", self.toggle_remote_inputs),
            ("📜 System History", self.view_history),
            ("🔥 Stress Test", self.run_stress_test),
            ("📈 Live Graphs", self.show_live_graphs)
        ]

        for text, command in controls:
            btn = create_control_button(self.control_frame, text, command)
            btn.pack(pady=8)

        # Remote inputs frame (initially hidden)
        self.setup_remote_inputs(parent)

    def setup_remote_inputs(self, parent):
        """Setup remote monitoring inputs"""
        self.remote_frame = ctk.CTkFrame(parent, fg_color=COLORS["card_bg"], corner_radius=15, height=100)
        
        ctk.CTkLabel(self.remote_frame, text="🔗 Remote System Connection", 
                    font=("Arial", 16, "bold"), text_color=COLORS["accent"]).pack(pady=15)

        input_frame = ctk.CTkFrame(self.remote_frame, fg_color="transparent")
        input_frame.pack(pady=10)

        # Input fields
        self.host_entry = ctk.CTkEntry(input_frame, placeholder_text="Host IP Address", 
                                     width=200, height=40, corner_radius=10,
                                     fg_color=COLORS["darker_bg"], border_color=COLORS["primary"])
        self.user_entry = ctk.CTkEntry(input_frame, placeholder_text="Username", 
                                     width=180, height=40, corner_radius=10,
                                     fg_color=COLORS["darker_bg"], border_color=COLORS["primary"])
        self.pass_entry = ctk.CTkEntry(input_frame, placeholder_text="Password", show="•", 
                                     width=180, height=40, corner_radius=10,
                                     fg_color=COLORS["darker_bg"], border_color=COLORS["primary"])
        
        connect_btn = ctk.CTkButton(input_frame, text="🚀 Connect", width=150, height=40,
                                   fg_color=COLORS["success"], hover_color="#00B248",
                                   font=("Arial", 12, "bold"), corner_radius=10,
                                   command=self.remote_connect)

        # Grid layout
        self.host_entry.grid(row=0, column=0, padx=8, pady=5)
        self.user_entry.grid(row=0, column=1, padx=8, pady=5)
        self.pass_entry.grid(row=0, column=2, padx=8, pady=5)
        connect_btn.grid(row=0, column=3, padx=8, pady=5)

    def setup_output_area(self, parent):
        """Setup the output text area"""
        self.output = create_output_text(parent)

    def setup_status_bar(self):
        """Setup the status bar"""
        status_frame = ctk.CTkFrame(self.app, fg_color=COLORS["card_bg"], height=30, corner_radius=0)
        status_frame.pack(fill="x", side="bottom")
        status_frame.pack_propagate(False)
        
        self.status_label = ctk.CTkLabel(status_frame, text="🟢 System Ready | SystemGuard Pro v1.0", 
                                       font=("Arial", 10), text_color=COLORS["text_secondary"])
        self.status_label.pack(side="left", padx=15)

    # ======================== EVENT HANDLERS =========================
    def toggle_remote_inputs(self):
        """Toggle remote inputs visibility"""
        if self.remote_frame.winfo_ismapped():
            self.remote_frame.pack_forget()
        else:
            self.remote_frame.pack(fill="x", padx=15, pady=10, after=self.control_frame)

    def local_monitoring(self):
        """Handle local monitoring"""
        self.output.delete("1.0", "end")
        self.output.insert("end", "🔍 Scanning System Components...\n\n", "scanning")
        
        data = get_all_local_info()
        for k, v in data.items():
            display_output(self.output, k, v)
        
        store_in_db("Local", data)
        self.output.insert("end", "✅ Local data stored in database\n", "success")

    def remote_connect(self):
        """Handle remote connection"""
        host = self.host_entry.get()
        user = self.user_entry.get()
        password = self.pass_entry.get()
        
        self.output.delete("1.0", "end")
        if not all([host, user, password]):
            self.output.insert("end", "❌ Please fill all connection fields\n", "error")
            return
            
        self.output.insert("end", f"🔗 Connecting to {host}...\n", "scanning")
        result = get_remote_info(host, user, password)
        display_output(self.output, "REMOTE SYSTEM", result)

    def run_stress_test(self):
        """Handle stress test execution"""
        seconds = simpledialog.askinteger("Stress Test", "Enter duration in seconds:", 
                                         minvalue=1, maxvalue=300)
        if seconds:
            self.output.delete("1.0", "end")
            self.output.insert("end", f"🔥 Starting CPU stress test for {seconds} seconds...\n\n", "warning")
            self.output.update()
            
            def on_complete():
                self.output.insert("end", "✅ Stress test completed successfully!\n", "success")
            
            run_stress_test_async(seconds, on_complete)

    def view_history(self):
        """Display system history"""
        self.output.delete("1.0", "end")
        self.output.insert("end", "📜 Loading History...\n\n", "scanning")
        
        rows = fetch_history()
        if not rows:
            self.output.insert("end", "No history found.\n", "info")
            return
            
        for r in rows:
            self.output.insert("end", f"🕒 {r[0]} | {r[1]}\n", "timestamp")
            self.output.insert("end", f"{r[2]}\n", "history_data")
            self.output.insert("end", "─" * 70 + "\n", "divider")

    def show_live_graphs(self):
        """Show live performance graphs"""
        start_dynamic_graphs(self.output)

    def run(self):
        """Start the application"""
        self.app.mainloop()

def main_ui():
    """Main UI entry point"""
    app = SystemGuardApp()
    app.run()