## 2024-05-22 - Replaced Alert Validation
**Learning:** The application was using native `alert()` for form validation, which disrupts the user flow and is poor for accessibility.
**Action:** Replace all instances of `alert()` validation with inline state-based validation using `aria-invalid` and `role="alert"`.
