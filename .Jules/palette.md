## 2024-05-22 - Form Validation Accessibility
**Learning:** The application initially used `alert()` for form validation, which interrupts user flow and is often missed by screen readers or considered an annoyance.
**Action:** Replace `alert()` calls with inline validation state (`questionError`), using `aria-invalid="true"` on the input and `role="alert"` on the error message to ensure immediate, non-intrusive feedback for all users.
