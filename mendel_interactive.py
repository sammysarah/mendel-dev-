import subprocess
import sys

def interactive_menu():
    while True:
        print("\n========================================")
        print("        MENDEL INTERACTIVE TERMINAL     ")
        print("========================================")
        print(" [1] Master Dashboard anzeigen")
        print(" [2] System Monitor / Status prüfen")
        print(" [3] Task-Logs anzeigen")
        print(" [4] Worker einmalig ausführen")
        print(" [5] Hintergrund-Daemon starten")
        print(" [6] Live-Checkout Links generieren")
        print(" [7] Verkauf simulieren")
        print(" [8] SQLite Backup erstellen")
        print(" [0] Beenden")
        print("========================================")
        
        choice = input("Wähle eine Option (0-8): ").strip()
        
        if choice == "1":
            subprocess.run(["python3", "/home/sammy/mendel-dev/mendel_dashboard.py"])
        elif choice == "2":
            subprocess.run(["python3", "/home/sammy/mendel-dev/system_monitor.py"])
        elif choice == "3":
            subprocess.run(["python3", "/home/sammy/mendel-dev/view_logs.py"])
        elif choice == "4":
            subprocess.run(["python3", "/home/sammy/mendel-dev/run_worker.py"])
        elif choice == "5":
            subprocess.run(["python3", "/home/sammy/mendel-dev/daemon_worker.py"])
        elif choice == "6":
            subprocess.run(["python3", "/home/sammy/mendel-dev/live_checkout.py"])
        elif choice == "7":
            subprocess.run(["python3", "/home/sammy/mendel-dev/simulate_sale.py"])
        elif choice == "8":
            subprocess.run(["python3", "/home/sammy/mendel-dev/backup_pipeline.py"])
        elif choice == "0":
            print("[+] Beende Mendel Interactive. Auf Wiedersehen!")
            sys.exit(0)
        else:
            print("[-] Ungültige Auswahl. Bitte wähle eine Zahl zwischen 0 und 8.")

if __name__ == "__main__":
    interactive_menu()
