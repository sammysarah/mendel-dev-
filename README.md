# Mendel Swarm Kit // Licensing & Automation Backend

Autonome Multi-Agenten System Architektur mit integrierter Revolut-Zahlungsabwicklung und automatisierter Lizenzschlüssel-Generierung.

## Endpunkte
- `POST /api/v1/payment/revolut-checkout` - Erstellt Zahlungslinks
- `POST /api/v1/payment/revolut-webhook` - Verarbeitet Zahlungseingänge & generiert Lizenzen
- `GET /api/v1/license/verify/{key}` - Überprüft Lizenzstatus
- `GET /admin` - Admin-Übersicht & Umsatzstatistik
