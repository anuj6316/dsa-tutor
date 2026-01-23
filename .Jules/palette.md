## 2026-01-23 - Inline Validation vs. Alerts
**Learning:** Using `alert()` for form validation disrupts user flow and lacks accessibility features like `aria-invalid` or visible error persistence. It creates a "hostile" UI.
**Action:** Always prefer inline state-based validation. Bind validation errors to specific form fields using `aria-describedby` and proper error roles (`role="alert"`) to guide both sighted and screen-reader users.
