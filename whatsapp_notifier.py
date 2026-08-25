import urllib.parse
import urllib.request
import json

# Nutzung eines leichten Gateways (z.B. CallMeBot API für private Direktbenachrichtigungen)
# Alternativ kann hier ein n8n-Webhook-Endpunkt eingetragen werden.
PHONE = "DEIN_TELEFONNUMMER"  # Format mit Ländervorwahl, z.B. 4915...
API_KEY = "DEIN_API_KEY"

def send_whatsapp(message):
    try:
        encoded_msg = urllib.parse.quote(message)
        url = f"https://api.callmebot.com/whatsapp.php?phone={PHONE}&text={encoded_msg}&apikey={API_KEY}"
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=5) as response:
            if response.status == 200:
                print("[+] WhatsApp-Benachrichtigung erfolgreich gesendet.")
            else:
                print(f"[-] WhatsApp-Gateway Fehler: Status {response.status}")
    except Exception as e:
        print(f"[*] WhatsApp Hinweis (Fallback aktiv): {e}")

if __name__ == "__main__":
    send_whatsapp("Mendel System: WhatsApp-Notifier erfolgreich initialisiert.")
