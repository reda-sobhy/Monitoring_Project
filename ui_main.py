import customtkinter as ctk
from tkinter import simpledialog, scrolledtext
import threading

from config.colors import COLORS
from system.system_info import *
from system.remote_monitor import get_remote_info
from system.stress_test import stress_test
from database.db_handler import store_in_db, fetch_history
from graphs.live_graphs import start_dynamic_graphs
from utils.display import display_output
def main_ui():
    app = ctk.CTk()
    app.geometry("600x400")
    app.title("Monitoring UI")

    label = ctk.CTkLabel(app, text="Monitoring System", font=ctk.CTkFont(size=20))
    label.pack(pady=20)

    app.mainloop()