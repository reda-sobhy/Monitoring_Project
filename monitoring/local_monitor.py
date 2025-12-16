"""
Local System Monitoring Functions
"""

import psutil
import cpuinfo
import platform
import subprocess
import wmi

def get_cpu_info():
    """Get detailed CPU information"""
    cpu = cpuinfo.get_cpu_info()
    freq = psutil.cpu_freq()
    return {
        "Name": cpu.get("brand_raw", "Unknown"),
        "Architecture": platform.machine(),
        "Cores": psutil.cpu_count(logical=False),
        "Threads": psutil.cpu_count(logical=True),
        "Clock Speed (MHz)": round(freq.current, 2) if freq else "N/A"
    }

def get_motherboard_info():
    """Get motherboard and BIOS information"""
    try:
        c = wmi.WMI()
        board = c.Win32_BaseBoard()[0]
        bios = c.Win32_BIOS()[0]
        return {
            "Manufacturer": board.Manufacturer, 
            "Product": board.Product, 
            "BIOS Version": bios.SMBIOSBIOSVersion
        }
    except Exception:
        return {"Manufacturer": "N/A", "Product": "N/A", "BIOS Version": "N/A"}

def get_os_info():
    """Get operating system information"""
    return {
        "System": platform.system(), 
        "Version": platform.version(), 
        "Architecture": platform.machine()
    }

def get_gpu_info():
    """Get GPU information"""
    try:
        result = subprocess.check_output(
            "wmic path win32_videocontroller get name,adapterram", 
            shell=True
        )
        return {"GPU": result.decode(errors="ignore").strip()}
    except Exception:
        return {"GPU": "Unavailable"}

def get_ram_info():
    """Get RAM usage information"""
    ram = psutil.virtual_memory()
    return {
        "Total (GB)": round(ram.total / (1024 ** 3), 2), 
        "Used (GB)": round(ram.used / (1024 ** 3), 2), 
        "Usage %": ram.percent
    }

def get_temps():
    """Get system temperatures"""
    try:
        w = wmi.WMI(namespace="root\\wmi")
        sensors = w.MSAcpi_ThermalZoneTemperature()
        temps = {}
        for s in sensors:
            t = (s.CurrentTemperature / 10.0) - 273.15
            temps[s.InstanceName.strip()] = f"{t:.1f} °C"
        return temps
    except Exception:
        return {"CPU Temp": "Unavailable"}

def get_network_info():
    """Get network usage statistics"""
    net = psutil.net_io_counters()
    return {
        "Sent (MB)": round(net.bytes_sent / (1024 ** 2), 2), 
        "Received (MB)": round(net.bytes_recv / (1024 ** 2), 2)
    }

def get_all_local_info():
    """Get all local system information"""
    return {
        "CPU": get_cpu_info(),
        "Motherboard": get_motherboard_info(),
        "OS": get_os_info(),
        "GPU": get_gpu_info(),
        "RAM": get_ram_info(),
        "Temps": get_temps(),
        "Network": get_network_info()
    }