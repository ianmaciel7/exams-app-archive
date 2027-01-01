"""Pure synthetic reference model for a nonmodal interruptible disclosure.

No browser, network, filesystem or active application is used.
Only the caller supplies response/motion events. The model has no expected
outcome inputs; assertions belong to the separate test module.
"""
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Disclosure:
    expanded: bool = False
    status: str = "idle"
    data: str | None = None
    focus: str = "trigger"
    request_id: int = 0
    motion_id: int = 0
    presenting: bool = False
    reduced_motion: bool = False


def transition(state: Disclosure, event: str, *, token: int | None = None,
               payload: str | None = None, reduced: bool | None = None) -> Disclosure:
    if event == "open":
        if state.expanded:
            return state
        return replace(state, expanded=True, status="pending", data=None,
                       request_id=state.request_id + 1, motion_id=state.motion_id + 1,
                       presenting=not state.reduced_motion)
    if event == "close":
        if not state.expanded:
            return state
        return replace(state, expanded=False, status="idle", data=None,
                       focus="trigger" if state.focus == "panel" else state.focus,
                       request_id=state.request_id + 1, motion_id=state.motion_id + 1,
                       presenting=not state.reduced_motion)
    if event == "focus-panel":
        return replace(state, focus="panel") if state.expanded else state
    if event == "focus-outside":
        return replace(state, focus="outside")
    if event == "retry":
        if not state.expanded or state.status != "failed":
            return state
        return replace(state, status="pending", request_id=state.request_id + 1)
    if event in ("response", "failure"):
        if not state.expanded or state.status != "pending" or token != state.request_id:
            return state
        if event == "failure":
            return replace(state, status="failed")
        return replace(state, status="loaded", data=payload)
    if event == "motion-finish":
        if not state.presenting or token != state.motion_id:
            return state
        return replace(state, presenting=False)
    if event == "motion-preference":
        if reduced is None:
            raise ValueError("A motion preference is required")
        if reduced == state.reduced_motion:
            return state
        if reduced:
            return replace(state, reduced_motion=True, presenting=False,
                           motion_id=state.motion_id + 1)
        return replace(state, reduced_motion=False)
    raise ValueError(f"Unknown transition event: {event}")
