import time
import subprocess
import os

def check_and_revive():
    print("[WATCHDOG] Initializing Mendel System Guard...")
    while True:
        # Prüfen ob FastAPI läuft
        res = os.system("pgrep -f uvicorn > /dev/null")
        if res != 0:
            print("[WATCHDOG] FastAPI Gateway offline. Restarting...")
            subprocess.Popen(["uvicorn", "core.mendel_api_gateway:app", "--host", "0.0.0.0", "--port", "8000"])
        
        # Bridge-Zyklus triggern
        if os.path.exists("core/mendel_n8n_bridge.py"):
            subprocess.run(["python3", "core/mendel_n8n_bridge.py"], stdout=subprocess.DEVNULL)

        time.sleep(10)

if __name__ == "__main__":
    check_and_revive()
