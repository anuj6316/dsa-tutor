## 2026-01-26 - [Inline Validation vs Alert]
**Learning:** Using `alert()` for form validation disrupts the user flow and is poor for accessibility. Replacing it with inline validation using `aria-invalid` and `role="alert"` significantly improves the experience.
**Action:** Always refactor `alert()` based validation to inline, state-driven validation with proper ARIA attributes.
