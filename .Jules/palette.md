# Palette's Journal

## 2025-02-05 - Inline Validation over Alerts
**Learning:** `alert()` interrupts the user flow and is often inaccessible to screen readers in a meaningful context. Users prefer non-intrusive, inline feedback that guides them to the error source.
**Action:** Replace all form validation `alert()` calls with inline error messages using `aria-invalid` and `role="alert"`.
