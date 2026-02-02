## 2024-05-22 - [Inline Validation Classes]
**Learning:** The application's design system expects `.required-star` (color: #d32f2f), `.inline-error` (color: #d32f2f, small text), and `textarea[aria-invalid="true"]` (red border) for form validation, but these were missing.
**Action:** Ensure these utility classes are present in `App.css` when implementing form validation to maintain consistency.
