#!/bin/bash
cd ~/mendel-dev
tmux kill-session -t arbeit 2>/dev/null
tmux new-session -d -s arbeit 'python3 mendel_fully_automated_revenue.py'
echo "[OK] Mendel Revenue Engine läuft aktiv in Tmux-Session 'arbeit'."
