import subprocess
import time
import os

DB_PATH = "/home/sammy/mendel-dev/nexus_queue.db"

def ensure_engine_running():
    result = subprocess.run(["tmux", "has-session", "-t", "arbeit"], capture_output=True)
    if result.returncode != 0:
        print("[DAEMON] Tmux-Session 'arbeit' tot. Starte Pipeline neu...")
        subprocess.run(["tmux", "new-session", "-d", "-s", "arbeit", "python3 mendel_fully_automated_revenue.py"])
    else:
        print("[DAEMON] Pipeline läuft stabil in Tmux-Session 'arbeit'.")

if __name__ == "__main__":
    print("Mendel Auto-Daemon gestartet. Überwache autonome Revenue-Pipeline...")
    while True:
        ensure_engine_running()
        time.sleep(10)
