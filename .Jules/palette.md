## 2026-01-28 - Inline Validation over Alerts
**Learning:** `alert()` stops the user flow completely and is often missed by screen readers or confusing. Inline validation with `aria-invalid` and `aria-describedby` keeps the user in context and is fully accessible.
**Action:** Always replace `alert()` based form validation with state-driven inline errors linked via ARIA attributes.
