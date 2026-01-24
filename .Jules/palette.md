## 2024-05-22 - Native Alerts for Validation
**Learning:** The application uses native `alert()` for form validation, which interrupts user flow and is not screen-reader friendly.
**Action:** Replace all instances of `alert()` with inline validation states using `aria-invalid` and descriptive error messages.
