"""
Live Graphs and Visualization
"""

import customtkinter as ctk
import psutil
import time
import threading
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from config.settings import COLORS

def start_dynamic_graphs(output):
    """Start live performance monitoring graphs"""
    graph_window = ctk.CTkToplevel()
    graph_window.title("📊 Live Performance Monitor")
    graph_window.geometry("1000x700")
    graph_window.configure(fg_color=COLORS["dark_bg"])
    
    # Header
    header = ctk.CTkFrame(graph_window, fg_color=COLORS["card_bg"], corner_radius=15, height=60)
    header.pack(fill="x", padx=20, pady=20)
    ctk.CTkLabel(header, text="📊 Live Performance Metrics", 
                font=("Arial", 20, "bold"), text_color=COLORS["accent"]).pack(pady=15)

    # Create figure and subplots
    fig = Figure(figsize=(10, 8), dpi=100, facecolor=COLORS["dark_bg"])
    ax_cpu = fig.add_subplot(311)
    ax_ram = fig.add_subplot(312)
    ax_net = fig.add_subplot(313)

    # Style the graphs
    for ax, title, color in [(ax_cpu, "CPU Usage %", "#00D4AA"), 
                            (ax_ram, "RAM Usage %", "#2196F3"), 
                            (ax_net, "Network Usage (MB)", "#FF9800")]:
        ax.set_facecolor(COLORS["darker_bg"])
        ax.set_title(title, color='white', fontsize=12, pad=10)
        ax.tick_params(colors='white')
        ax.grid(True, alpha=0.3)
        ax.set_ylabel(title.split(' ')[0], color='white')

    # Initialize data arrays
    x_data, cpu_data, ram_data, net_sent_data, net_recv_data = [], [], [], [], []
    start_time = time.time()

    # Create canvas
    canvas = FigureCanvasTkAgg(fig, master=graph_window)
    canvas.get_tk_widget().pack(fill="both", expand=True, padx=20, pady=10)

    def update_graphs():
        """Update graphs with live data"""
        while graph_window.winfo_exists():
            elapsed = time.time() - start_time
            x_data.append(round(elapsed, 1))
            
            # Collect system data
            cpu_data.append(psutil.cpu_percent(interval=0.5))
            
            ram = psutil.virtual_memory()
            ram_data.append(ram.percent)
            
            net = psutil.net_io_counters()
            net_sent_data.append(net.bytes_sent / (1024 ** 2))
            net_recv_data.append(net.bytes_recv / (1024 ** 2))
            
            # Limit data points
            if len(x_data) > 60:
                x_data.pop(0); cpu_data.pop(0); ram_data.pop(0)
                net_sent_data.pop(0); net_recv_data.pop(0)
            
            # Update plots
            ax_cpu.clear(); ax_ram.clear(); ax_net.clear()
            
            # Reapply styling and plot data
            ax_cpu.set_facecolor(COLORS["darker_bg"])
            ax_cpu.plot(x_data, cpu_data, color="#00D4AA", linewidth=2)
            ax_cpu.set_ylabel("CPU %", color='white'); ax_cpu.set_ylim(0, 100)
            ax_cpu.tick_params(colors='white')
            ax_cpu.grid(True, alpha=0.3)
            
            ax_ram.set_facecolor(COLORS["darker_bg"])
            ax_ram.plot(x_data, ram_data, color="#2196F3", linewidth=2)
            ax_ram.set_ylabel("RAM %", color='white'); ax_ram.set_ylim(0, 100)
            ax_ram.tick_params(colors='white')
            ax_ram.grid(True, alpha=0.3)
            
            ax_net.set_facecolor(COLORS["darker_bg"])
            ax_net.plot(x_data, net_sent_data, label="Sent MB", color="#FF9800", linewidth=2)
            ax_net.plot(x_data, net_recv_data, label="Received MB", color="#E91E63", linewidth=2)
            ax_net.legend(facecolor=COLORS["card_bg"], labelcolor='white')
            ax_net.set_ylabel("Network (MB)", color='white')
            ax_net.tick_params(colors='white')
            ax_net.grid(True, alpha=0.3)
            
            fig.tight_layout()
            canvas.draw()
            time.sleep(1)

    # Start graph updates in separate thread
    threading.Thread(target=update_graphs, daemon=True).start()