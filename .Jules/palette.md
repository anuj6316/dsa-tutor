## 2026-02-05 - [Inline Validation vs Alert]
**Learning:** `alert()` interrupts the user flow and is often inaccessible or confusing. Inline validation using `aria-invalid` and `role="alert"` allows users to fix errors while maintaining context and focus.
**Action:** Replace `alert()` calls with state-based inline error messages that appear immediately when validation fails, ensuring `aria` attributes link the error to the input.
