import time
import subprocess

INTERVAL = 30

def run_loop():
    print(f"[+] Mendel Daemon gestartet. Intervall: {INTERVAL}s")
    while True:
        try:
            subprocess.run(["python3", "/home/sammy/mendel-dev/run_worker.py"])
        except Exception as e:
            print(f"[-] Daemon Fehler: {e}")
        time.sleep(INTERVAL)

if __name__ == "__main__":
    run_loop()
