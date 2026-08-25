import sqlite3
import subprocess

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def show_audit():
    print("================ WURZEL-AUDIT ================")
    
    # Master-Prozess Check
    pid = subprocess.getoutput("pgrep -f mendel_master.py")
    if pid:
        print(f"[+] Master-Orchestrator: ACTIVE (PID {pid.strip()})")
    else:
        print("[-] Master-Orchestrator: INACTIVE")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    try:
        cursor.execute("SELECT SUM(amount_cents) FROM revenue WHERE status = 'paid'")
        total = cursor.fetchone()[0] or 0
        print(f"[+] Gesamteinnahmen: {total / 100:.2f} EUR")
    except Exception:
        print("[-] Keine Umsatzdaten verfügbar.")

    try:
        cursor.execute("SELECT COUNT(*) FROM products")
        products_count = cursor.fetchone()[0]
        print(f"[+] Aktive Produkte im Funnel: {products_count}")
    except Exception:
        print("[-] Keine Produkte gefunden.")

    try:
        cursor.execute("SELECT COUNT(*) FROM licenses")
        licenses_count = cursor.fetchone()[0]
        print(f"[+] Ausgestellte Lizenzen: {licenses_count}")
    except Exception:
        print("[-] Keine Lizenzen gefunden.")

    conn.close()
    print("==============================================")

if __name__ == "__main__":
    show_audit()
