# ============================================================
# MOTOR DE FIREWALL — Bloqueo real de IPs
# ============================================================
import subprocess
import sqlite3
from datetime import datetime

def bloquear_ip(ip, razon):
    try:
        subprocess.run(["iptables", "-A", "INPUT", "-s", ip, "-j", "DROP"], check=True)
        print(f"IP {ip} bloqueada con iptables.")
    except:
        try:
            with open("/etc/hosts.deny", "a") as f:
                f.write(f"ALL: {ip}\n")
            print(f"IP {ip} bloqueada en hosts.deny.")
        except:
            return False
    conn = sqlite3.connect("otero_engine.db")
    c = conn.cursor()
    now = datetime.now().isoformat()
    c.execute("INSERT OR REPLACE INTO ip_bloqueadas (ip, razon, bloqueado) VALUES (?, ?, ?)", (ip, razon, now))
    conn.commit()
    conn.close()
    return True
