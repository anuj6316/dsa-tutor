## 2024-05-22 - Accessible Inline Validation
**Learning:** The application relied on `alert()` for form validation, which disrupts the user flow and is poor for accessibility.
**Action:** Replaced `alert()` with inline validation using `aria-invalid`, `aria-describedby`, and `role="alert"` for error messages. This pattern should be standard for all forms.
