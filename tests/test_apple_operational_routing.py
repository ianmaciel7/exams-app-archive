"""Verify local skill routes, preserved shared contracts and example coverage.
Static tests do not establish model or client invocation quality."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1] / "plugins" / "exams-archive-native" / "skills"
MODULES = ("adaptive-workspace-design", "runtime-ui-verification", "agent-action-context-quality")


class AppleOperationalRoutingTests(unittest.TestCase):
    def test_entrypoints_route_to_all_three_modules(self):
        for entry in ("shared-ux-knowledge", "apple-hig-design-craft", "archive-research"):
            body = (ROOT / entry / "SKILL.md").read_text(encoding="utf-8")
            for module in MODULES:
                with self.subTest(entry=entry, module=module):
                    self.assertIn(module, body)
                    target = ROOT / module / "SKILL.md"
                    self.assertTrue(target.is_file())
                    self.assertRegex(target.read_text(encoding="utf-8"), rf"(?m)^name: {re.escape(module)}$")

    def test_craft_reference_and_negative_routing_fixture(self):
        body = (ROOT / "apple-hig-design-craft" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("references/operational-craft.md", body)
        craft = (ROOT / "apple-hig-design-craft" / "references" / "operational-craft.md").read_text(encoding="utf-8")
        for name in ("Optical alignment", "Optical sizing", "Visual balance", "Shape grammar", "Progressive disclosure", "Interaction choreography", "Design restraint", "Platform adaptation"):
            self.assertIn(name, craft)
        shared = (ROOT / "shared-ux-knowledge" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("search historical image by SHA -> existing archive retrieval only", shared)
        self.assertIn("not measured host outcomes", shared)
        self.assertIn("Mandatory anti-slop delivery gate", shared)


if __name__ == "__main__":
    unittest.main()
