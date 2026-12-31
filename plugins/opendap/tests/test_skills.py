"""The plugin's skills: named <domain>-<task>, each a short procedure that calls tools, and every /opendap: reference
in this repository names a skill that exists."""
import os
import pathlib
import re
import unittest

# Tests never inherit a hook's GIT_* variables (HL-64); this module runs no git, but keeps the rule.
for _k in [k for k in os.environ if k.startswith("GIT_")]:
    del os.environ[_k]

PLUGIN = pathlib.Path(__file__).resolve().parents[1]
REPO = PLUGIN.parents[1]
SKILLS = PLUGIN / "skills"
# The domains a contributor skill serves: a root or discipline of the project (RFC 0017 naming, `<domain>-<task>`).
DOMAINS = {"docs", "licensing", "hardware", "electronics", "mechanical", "software", "workspace"}
NAME = re.compile(r"^([a-z]+)-[a-z]+(-[a-z]+)*$")
FRONT = re.compile(r"\A---\nname: (?P<name>[^\n]+)\ndescription: (?P<description>[^\n]+)\n---\n")
REF = re.compile(r"/opendap:([a-z0-9-]+)")
MAX_LINES = 60  # a procedure that points to specs and tools, never a copy of them


def skills():
    return sorted(p for p in SKILLS.iterdir() if p.is_dir())


class Skills(unittest.TestCase):
    def test_every_skill_is_named_domain_task(self):
        for d in skills():
            m = NAME.match(d.name)
            self.assertTrue(m, d.name)
            self.assertIn(m[1], DOMAINS, d.name)

    def test_the_front_matter_names_the_folder(self):
        for d in skills():
            m = FRONT.match((d / "SKILL.md").read_text())
            self.assertTrue(m, d.name)
            self.assertEqual(m["name"], d.name)
            self.assertGreater(len(m["description"]), 40, d.name)

    def test_a_skill_is_a_short_procedure_that_calls_a_tool(self):
        for d in skills():
            text = (d / "SKILL.md").read_text()
            self.assertLessEqual(len(text.splitlines()), MAX_LINES, d.name)
            self.assertRegex(text, r"`odw [a-z]", d.name)

    def test_every_reference_names_an_existing_skill(self):
        names = {d.name for d in skills()}
        for path in REPO.rglob("*.md"):
            if ".git" in path.parts:
                continue
            for ref in REF.findall(path.read_text()):
                self.assertIn(ref, names, f"{path.relative_to(REPO)}: /opendap:{ref}")


if __name__ == "__main__":
    unittest.main()
