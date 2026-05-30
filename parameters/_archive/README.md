# Archive — Veraltete Parameter

Parameter die aus dem Live-Set entfernt wurden, weil sie nicht mehr relevant sind.

Hier zur **historischen Referenz**. Audit-Engine ignoriert sie. Bestehende `client_audits` bleiben als Historie in der DB erhalten.

Jeder archivierte Parameter trägt zusätzlich:
- `archived: true`
- `archived_at`: Datum
- `archived_reason`: warum (z.B. „Adoption < 1 % seit 6 Monaten")
