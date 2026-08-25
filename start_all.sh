#!/bin/bash
echo "[*] Starte Mendel System-Dienste..."

# FastAPI Bridge starten (falls nicht läuft)
if ! lsof -i :8002 > /dev/null; then
    python3 /home/sammy/mendel-dev/fastapi_bridge.py &
    echo "[+] FastAPI Bridge gestartet auf Port 8002."
else
    echo "[•] FastAPI Bridge läuft bereits."
fi

# Daemon Worker starten
python3 /home/sammy/mendel-dev/daemon_worker.py &
echo "[+] Mendel Daemon Worker gestartet."

echo "[+] Alle Dienste aktiv. Nutze 'python3 mendel_cli.py menu' für das Interaktiv-Menü."
