# SystemState

This component has no runtime bundle. Use its documented guidelines to implement it.

## Notes


Loading, error and empty states of the reading surface.

- Loading only while real data work happens; skeletons reserve geometry and the label stays textual.
- Error: `role="alert"`, plain cause, retry, and keep valid previous state.
- Empty: no import or creation action (out of scope).

Preview: `components/SystemState/preview.html`.
