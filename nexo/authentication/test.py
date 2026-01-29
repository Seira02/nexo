import psutil
import requests
import time
import socket
import platform
from datetime import datetime

API_URL = "http://127.0.0.1:8000/api/live/"

# 🔥 Prime CPU calculation (IMPORTANT)
psutil.cpu_percent(interval=None)
print("Starting system metrics collection...")

def get_top_processes():
    processes = []
    for p in psutil.process_iter(['pid', 'name', 'cpu_percent', 'memory_percent']):
        try:
            processes.append({
                "pid": p.info['pid'],
                "name": p.info['name'],
                "cpu": round(p.info['cpu_percent'], 1),
                "memory": f"{round(p.info['memory_percent'], 1)}%"
            })
        except:
            pass
    return sorted(processes, key=lambda x: x["cpu"], reverse=True)[:5]

while True:
    cpu_usage = psutil.cpu_percent(interval=None)
    mem = psutil.virtual_memory()
    disk = psutil.disk_usage("C:\\")
    net = psutil.net_io_counters()

    payload = {
        "system": {
            "hostname": socket.gethostname(),
            "os": platform.system(),
            "uptime_sec": int(time.time() - psutil.boot_time())
        },

        "cpu": {
            "usage": cpu_usage,
            "cores": psutil.cpu_count(),
            "per_core": psutil.cpu_percent(percpu=True)
        },

        "memory": {
            "percent": mem.percent,
            "used": f"{round(mem.used/(1024**3),2)} GB",
            "total": f"{round(mem.total/(1024**3),2)} GB"
        },

        "disk": {
            "percent": disk.percent,
            "used": f"{round(disk.used/(1024**3),2)} GB",
            "total": f"{round(disk.total/(1024**3),2)} GB"
        },

        "network": {
            "download": round(net.bytes_recv / (1024**2), 2),
            "upload": round(net.bytes_sent / (1024**2), 2),
            "total": round((net.bytes_recv + net.bytes_sent) / (1024**2), 2)
        },

        "top_processes": get_top_processes(),
        "timestamp": datetime.utcnow().isoformat()
    }

    try:
        requests.post(API_URL, json=payload, timeout=1)
    except:
        pass

    time.sleep(1)   # 🔥 EXACT 1 SECOND
