"""Standalone browser check; all input is fictional and all network requests forbidden."""
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
import unittest

from playwright.sync_api import sync_playwright


HTML = Path(__file__).with_name("offline.html").read_text(encoding="utf-8")


class OfflinePreviewBrowserTests(unittest.TestCase):
    def test_update_failure_visibility_and_deadline(self):
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=os.environ.get("CHROMIUM_EXECUTABLE"))
            try:
                page = browser.new_page()
                requests = []
                def forbid(route):
                    requests.append(route.request.url)
                    route.abort()
                page.route("**/*", forbid)
                start = datetime(2027, 1, 1, tzinfo=timezone.utc)
                page.clock.install(time=start)
                page.clock.pause_at(start + timedelta(seconds=1))
                page.set_content(HTML)
                iframe = page.frame_locator("#preview")
                self.assertEqual(iframe.locator("h1").inner_text(), "Revisão 1")
                iframe.get_by_role("button").click()
                self.assertEqual(iframe.get_by_role("button").inner_text(), "Funcionou!")
                page.clock.run_for(2000)
                self.assertIn("2 consultas", page.locator("#status").inner_text())
                # An unchanged revision must not replace the iframe's live state.
                self.assertEqual(iframe.get_by_role("button").inner_text(), "Funcionou!")
                page.locator("#advance").click()
                page.locator("#fail").click()
                page.clock.run_for(2000)
                self.assertIn("Falha fictícia", page.locator("#status").inner_text())
                self.assertEqual(iframe.locator("h1").inner_text(), "Revisão 1")
                self.assertEqual(iframe.get_by_role("button").inner_text(), "Funcionou!")
                page.locator("#refresh").click()
                page.clock.run_for(3900)
                self.assertIn("Falha fictícia", page.locator("#status").inner_text())
                # Synthetic visibility event, no OS/browser visibility claim.
                page.evaluate("""() => {
                    Object.defineProperty(document, 'hidden', {configurable: true, value: true});
                    document.dispatchEvent(new Event('visibilitychange'));
                }""")
                page.clock.run_for(5000)
                self.assertEqual(iframe.locator("h1").inner_text(), "Revisão 1")
                page.evaluate("""() => {
                    Object.defineProperty(document, 'hidden', {configurable: true, value: false});
                    document.dispatchEvent(new Event('visibilitychange'));
                }""")
                self.assertEqual(iframe.locator("h1").inner_text(), "Revisão 2")
                self.assertIn("4 consultas", page.locator("#status").inner_text())
                self.assertEqual(iframe.get_by_role("button").inner_text(), "Testar interação")
                page.clock.run_for(45000)
                self.assertIn("Simulação encerrada", page.locator("#status").inner_text())
                self.assertTrue(page.locator("#refresh").is_disabled())
                self.assertEqual(iframe.locator("h1").inner_text(), "Revisão 2")
                self.assertEqual(requests, [])
            finally:
                browser.close()


    def test_manual_stop_preserves_frame_and_disables_controls(self):
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=os.environ.get("CHROMIUM_EXECUTABLE"))
            try:
                page = browser.new_page()
                requests = []
                def forbid(route):
                    requests.append(route.request.url)
                    route.abort()
                page.route("**/*", forbid)
                start = datetime(2027, 1, 1, tzinfo=timezone.utc)
                page.clock.install(time=start)
                page.clock.pause_at(start + timedelta(seconds=1))
                page.set_content(HTML)
                iframe = page.frame_locator("#preview")
                iframe.get_by_role("button").click()
                page.locator("#advance").click()
                page.locator("#stop").click()
                status = page.locator("#status").inner_text()
                self.assertIn("Simulação encerrada", status)
                for control in ("advance", "fail", "refresh", "stop"):
                    self.assertTrue(page.locator("#" + control).is_disabled())
                page.clock.run_for(50000)
                self.assertEqual(page.locator("#status").inner_text(), status)
                self.assertEqual(iframe.locator("h1").inner_text(), "Revisão 1")
                self.assertEqual(iframe.get_by_role("button").inner_text(), "Funcionou!")
                self.assertEqual(requests, [])
            finally:
                browser.close()



if __name__ == "__main__":
    unittest.main()
