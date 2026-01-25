## 2026-01-25 - Form Validation Accessibility
**Learning:** Reliance on `alert()` for form validation creates a poor experience for screen reader users and interrupts the workflow. It also feels outdated and unpolished compared to inline validation.
**Action:** Use inline validation with `aria-invalid` and `role="alert"` for immediate, non-blocking feedback. Ensure the error message is programmatically associated with the input field.
