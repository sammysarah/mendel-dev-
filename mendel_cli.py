import sys
import subprocess

def main():
    if len(sys.argv) < 2:
        print("Nutzung: python3 mendel_cli.py [status|dashboard|monitor|backup|worker|traffic|launch|live-links|simulate|daemon|logs|n8n|menu|start|health|finalize]")
        return
    
    cmd = sys.argv[1]
    
    if cmd == "status":
        subprocess.run(["python3", "/home/sammy/mendel-dev/system_monitor.py"])
    elif cmd == "dashboard":
        subprocess.run(["python3", "/home/sammy/mendel-dev/mendel_dashboard.py"])
    elif cmd == "monitor":
        subprocess.run(["python3", "/home/sammy/mendel-dev/system_monitor.py"])
    elif cmd == "backup":
        subprocess.run(["python3", "/home/sammy/mendel-dev/backup_pipeline.py"])
    elif cmd == "worker":
        subprocess.run(["python3", "/home/sammy/mendel-dev/run_worker.py"])
    elif cmd == "daemon":
        subprocess.run(["python3", "/home/sammy/mendel-dev/daemon_worker.py"])
    elif cmd == "logs":
        subprocess.run(["python3", "/home/sammy/mendel-dev/view_logs.py"])
    elif cmd == "n8n":
        subprocess.run(["python3", "/home/sammy/mendel-dev/trigger_n8n.py"])
    elif cmd == "traffic":
        subprocess.run(["python3", "/home/sammy/mendel-dev/traffic_agent.py"])
    elif cmd == "launch":
        subprocess.run(["python3", "/home/sammy/mendel-dev/launch_campaigns.py"])
    elif cmd == "live-links":
        subprocess.run(["python3", "/home/sammy/mendel-dev/live_checkout.py"])
    elif cmd == "simulate":
        subprocess.run(["python3", "/home/sammy/mendel-dev/simulate_sale.py"])
    elif cmd == "menu":
        subprocess.run(["python3", "/home/sammy/mendel-dev/mendel_interactive.py"])
    elif cmd == "start":
        subprocess.run(["bash", "/home/sammy/mendel-dev/start_all.sh"])
    elif cmd == "health":
        subprocess.run(["python3", "/home/sammy/mendel-dev/health_check.py"])
    elif cmd == "finalize":
        subprocess.run(["python3", "/home/sammy/mendel-dev/finalize_mendel.py"])
    else:
        print(f"[-] Unbekannter Befehl: {cmd}")

if __name__ == "__main__":
    main()
