import os

filepath = "data/audit_trace.log"
if not os.path.exists(filepath):
    print("[FAIL] Keine Log-Datei für Manipulations-Test gefunden.")
    exit(1)

with open(filepath, "r") as f:
    lines = f.readlines()

if len(lines) < 2:
    print("[FAIL] Zu wenige Log-Einträge für Test.")
    exit(1)

# Manipuliere ein Detail in Zeile 1
parts = lines[0].split("|")
parts[4] = '{"niche":"HACKED_VAL"}'
lines[0] = "|".join(parts)

with open(filepath, "w") as f:
    f.writelines(lines)

print("[SUCCESS] Zeile 1 wurde künstlich manipuliert.")
