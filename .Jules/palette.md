## 2024-05-22 - Moving away from Alert-based Validation
**Learning:** The application relied on `alert()` for form validation, which interrupts user flow and is poor for accessibility.
**Action:** Replace `alert()` calls with inline state-based validation (`aria-invalid`, `role="alert"`) to provide immediate, non-intrusive feedback.
