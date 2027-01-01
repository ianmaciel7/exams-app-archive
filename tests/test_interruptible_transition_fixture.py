"""Tests of the pure synthetic disclosure transition contract."""
import importlib.util
from pathlib import Path
import sys
import unittest

PATH = Path(__file__).resolve().parent / "fixtures" / "interruptible_transition_model.py"
spec = importlib.util.spec_from_file_location("interruptible_transition_model", PATH)
fixture = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = fixture
spec.loader.exec_module(fixture)
Disclosure = fixture.Disclosure
transition = fixture.transition


class InterruptibleTransitionTests(unittest.TestCase):
    def test_open_close_reopen_rejects_old_request_and_motion(self):
        first = transition(Disclosure(), "open")
        self.assertTrue(first.expanded)
        self.assertEqual(first.status, "pending")
        self.assertTrue(first.presenting)
        closed = transition(transition(first, "focus-panel"), "close")
        self.assertFalse(closed.expanded)
        self.assertEqual(closed.focus, "trigger")
        again = transition(closed, "open")
        self.assertNotEqual(again.motion_id, closed.motion_id)
        self.assertNotEqual(again.request_id, first.request_id)
        for state in (first, closed):
            self.assertEqual(transition(again, "motion-finish", token=state.motion_id), again)
            self.assertEqual(transition(again, "response", token=state.request_id, payload="old"), again)
        new = transition(again, "response", token=again.request_id, payload="new")
        self.assertEqual((new.status, new.data, new.presenting), ("loaded", "new", True))
        finished = transition(new, "motion-finish", token=again.motion_id)
        self.assertEqual((finished.expanded, finished.status, finished.data, finished.presenting),
                         (True, "loaded", "new", False))

    def test_reduced_motion_midflight_does_not_cancel_active_request(self):
        state = transition(Disclosure(), "open")
        reduced = transition(state, "motion-preference", reduced=True)
        self.assertTrue(reduced.expanded)
        self.assertFalse(reduced.presenting)
        self.assertEqual(reduced.request_id, state.request_id)
        self.assertNotEqual(reduced.motion_id, state.motion_id)
        self.assertEqual(transition(reduced, "motion-finish", token=state.motion_id), reduced)
        loaded = transition(reduced, "response", token=state.request_id, payload="fictional")
        self.assertEqual((loaded.status, loaded.data), ("loaded", "fictional"))
        resumed = transition(loaded, "motion-preference", reduced=False)
        self.assertFalse(resumed.presenting)
        self.assertEqual(resumed.request_id, loaded.request_id)
        self.assertTrue(transition(resumed, "close").presenting)

    def test_initial_reduced_motion_and_duplicate_events(self):
        state = transition(Disclosure(reduced_motion=True), "open")
        self.assertFalse(state.presenting)
        self.assertEqual(state.status, "pending")
        self.assertEqual(transition(state, "open"), state)
        closed = transition(state, "close")
        self.assertFalse(closed.expanded)
        self.assertFalse(closed.presenting)
        self.assertEqual(transition(closed, "close"), closed)
        self.assertEqual(transition(closed, "response", token=state.request_id, payload="late"), closed)

    def test_failure_retry_rejects_late_failure_and_duplicate_response(self):
        opened = transition(Disclosure(), "open")
        failed = transition(opened, "failure", token=opened.request_id)
        self.assertEqual(failed.status, "failed")
        retried = transition(failed, "retry")
        self.assertEqual(retried.status, "pending")
        self.assertEqual(retried.motion_id, failed.motion_id)
        self.assertEqual(transition(retried, "failure", token=opened.request_id), retried)
        loaded = transition(retried, "response", token=retried.request_id, payload="fresh")
        self.assertEqual(transition(loaded, "response", token=retried.request_id, payload="duplicate"), loaded)
        self.assertEqual(loaded.data, "fresh")

    def test_focus_preserved_when_not_inside_panel(self):
        opened = transition(Disclosure(), "open")
        self.assertEqual(opened.focus, "trigger")
        outside = transition(opened, "focus-outside")
        closed = transition(outside, "close")
        self.assertEqual(closed.focus, "outside")
        reopened = transition(closed, "open")
        self.assertEqual(reopened.focus, "outside")
        completed = transition(reopened, "response", token=reopened.request_id, payload="ok")
        self.assertEqual(completed.focus, "outside")
        self.assertEqual(transition(closed, "focus-panel"), closed)

    def test_current_motion_can_finish_before_response(self):
        opened = transition(Disclosure(), "open")
        settled = transition(opened, "motion-finish", token=opened.motion_id)
        self.assertEqual((settled.expanded, settled.status, settled.data, settled.presenting),
                         (True, "pending", None, False))
        result = transition(settled, "response", token=settled.request_id, payload="ok")
        self.assertEqual(result.status, "loaded")


if __name__ == "__main__":
    unittest.main()
