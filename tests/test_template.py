"""Exercise the rendering helpers that actually ship in the skill archive."""
import json
import re
import shutil
import subprocess
import unittest
import xml.etree.ElementTree as ET
from zipfile import ZipFile

from test_distribution import NAME, ROOT, ZIP, luminance


class Template(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with ZipFile(ZIP) as archive:
            cls.template = archive.read(f"{NAME}/references/template.md").decode()
            cls.theme = archive.read(f"{NAME}/references/theme.md").decode()
            cls.skill = archive.read(f"{NAME}/SKILL.md").decode()
        cls.script = cls.template.split("<script>")[1].split("</script>")[0]

    def evaluate(self, expression):
        if not shutil.which("node"):
            self.skipTest("Node required to exercise packaged JavaScript helpers")
        result = subprocess.check_output(
            ["node", "-e", self.script + "\nconsole.log(JSON.stringify(" + expression + "))"],
            text=True)
        return json.loads(result)

    def test_contract(self):
        version = json.loads((ROOT / "plugins" / NAME / ".claude-plugin/plugin.json").read_text())["version"]
        for page in [self.template, self.skill, (ROOT / "README.md").read_text()]:
            self.assertIn(version, page)
        self.assertEqual(self.skill.count("**Wait.**"), 2)
        self.assertIn("both default to no", self.skill)
        self.assertIn("public company name and country/region", self.theme)
        self.assertIn("Restricted always uses neutral", self.theme)
        self.assertIn("reject/regenerate preflight", self.skill)
        self.assertNotRegex(self.script, r"fetch\(|https?://|setInterval|localStorage|eval\(")
        self.assertNotRegex(self.template, r"overflow:\s*(auto|scroll)|type=.range")

    def test_resolved_pairs(self):
        pairs = re.findall(r"(#[A-F0-9]{6})/(#[A-F0-9]{6})", self.theme)
        self.assertEqual(len(pairs), 9)
        pairs.extend([("#003B71", "#FF5011"), ("#FFFFFF", "#777777")])
        themes = self.evaluate(f"{json.dumps(pairs)}.map(p=>resolveTheme(...p))")
        for theme in themes:
            for a, b in [("field", "onField"), ("accent", "onAccent"), ("surface", "ink")]:
                low, high = sorted(luminance(theme[k][1:]) for k in (a, b))
                self.assertGreaterEqual((high + .05) / (low + .05), 4.5)
        self.assertEqual(themes[-2]["onAccent"], "#000000")

    def test_artwork_contract(self):
        keys = set("motor health travel home other life motorcycle pet business".split())
        with ZipFile(ZIP) as archive:
            guide = archive.read(f"{NAME}/references/policy-types.md").decode()
            rows = re.findall(r"\| `(\w+)` \|", guide)
            self.assertEqual(len(rows), 15)
            self.assertEqual(set(rows), keys)
            self.assertEqual(set(re.findall(r"\| (\w+) \| #", self.theme)), keys)
            images = {archive.read(f"{NAME}/assets/{k}.png") for k in keys}
            self.assertEqual(len(images), len(keys))
            for png in images:
                self.assertTrue(png.startswith(b"\x89PNG\r\n\x1a\n"))
                self.assertEqual(png[25], 6)  # RGBA
        self.assertEqual(set(self.evaluate("Object.keys(motifs)")), keys)

    def test_vector_foreground_and_transparency(self):
        symbols = self.evaluate("""Object.keys(motifs).map(key=>
            ['#003B71','#FFDB84'].map(field=>symbolSVG(key,resolveTheme(field,'#FFFFFF').onField)))""")
        for pair in symbols:
            paths = []
            for svg, color in zip(pair, ('white', 'black')):
                root = ET.fromstring(svg)
                self.assertEqual(set(root.attrib), {'viewBox'})
                self.assertEqual([node.tag for node in root], ['path'] * 3)
                self.assertEqual(root[0].get('fill'), color)
                self.assertEqual(root[0].get('fill-rule'), 'evenodd')
                paths.append([node.attrib['d'] for node in root])
            self.assertEqual(*paths)

    def test_policy_display(self):
        cases = [
            ({}, ""),
            (dict(policyNumber="   "), ""),
            (dict(policyNumber=None), ""),
            (dict(policyNumber=123), ""),
            (dict(policyNumber="00"), "00"),
            (dict(policyNumber="00-DEMO /aB.  ๐๙"), "00-DEMO /aB.  ๐๙"),
            (dict(policyNumber="DEMO-***"), "DEMO-***"),
            (dict(policyNumber="DEMO-789", policyMode="masked"), "•••789"),
            (dict(policyNumber="•••789", policyMode="masked"), "•••789"),
            (dict(policyNumber="ABC", policyMode="masked"), ""),
            (dict(policyNumber="DEMO-789", restricted=True), ""),
            (dict(policyNumber="DEMO-789", policyMode="omit"), ""),
            (dict(policyNumber="DEMO-789", policyMode="unknown"), ""),
        ]
        inputs, expected = zip(*cases)
        self.assertEqual(self.evaluate(f"{json.dumps(inputs)}.map(policyDisplay)"), list(expected))

    def test_local_dates(self):
        cases = [
            ({}, ["No date", ""]),
            (dict(due="2026-12-29"), ["Due in 12 days", "29 Dec 2026"]),
            (dict(due="2026-12-18"), ["Due in 1 day", "18 Dec 2026"]),
            (dict(due="2026-12-16"), ["Overdue", "16 Dec 2026"]),
            (dict(due="2026-12-17", end="2026-12-16"), ["Cover ended", "16 Dec 2026"]),
            (dict(due="2026-12-18", end="2026-12-18"), ["Due & cover ends in 1 day", "18 Dec 2026"]),
            (dict(end="2026-12-17"), ["Cover ends today", "17 Dec 2026"]),
            (dict(restricted=True, due="2026-12-18"), ["1 day", ""]),
            (dict(restricted=True, end="2026-12-16"), ["Past date", ""]),
        ]
        inputs, expected = zip(*cases)
        self.assertEqual(self.evaluate(f"{json.dumps(inputs)}.map(d=>status(d,new Date(2026,11,17,23)))"),
                         list(expected))
