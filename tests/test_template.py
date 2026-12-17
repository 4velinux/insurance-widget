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
        for page in [self.template, self.skill, (ROOT / "plugins" / NAME / "README.md").read_text(),
                     (ROOT / "plugins" / NAME / "PRIVACY.md").read_text()]:
            self.assertIn(version, page)
        self.assertEqual(self.skill.count("**Wait.**"), 1)
        self.assertIn("both default to no", self.skill)
        self.assertIn("Never ask the person to choose buttons", self.skill)
        self.assertIn("Never infer WhatsApp", self.skill)
        self.assertIn("explicit user tap", self.skill)
        self.assertIn("Never auto-send or prefill", self.skill)
        self.assertNotIn("claims first", self.template)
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

    def plans(self, cases):
        scope = dict(insurer="Example", region="TH", product="Demo")
        inputs = []
        for records, options in cases:
            candidates = [{**scope, "verified": True, **item} for item in records]
            inputs.append(dict(scope, candidates=candidates, hosts=["example.org"], **options))
        return self.evaluate(f"{json.dumps(inputs)}.map(d=>planActions(d).map(a=>a.kind))")

    def test_verified_priority_and_overrides(self):
        line = dict(kind="line", target="https://line.me/R/ti/p/%40example")
        whatsapp = dict(kind="whatsapp", target="https://wa.me/12025550149")
        messenger = dict(kind="messenger", target="https://m.me/example")
        telegram = dict(kind="telegram", target="https://t.me/example")
        contact = dict(kind="contact", target="https://example.org/contact")
        call = dict(kind="call", target="+12025550149")
        chat = dict(kind="chat", target="https://example.org/chat")
        all_records = [line, whatsapp, messenger, telegram, chat, contact, call]
        for channel in all_records[:5]:
            with self.subTest(channel=channel["kind"]):
                self.assertEqual(self.plans([(all_records, {"prefer": channel["kind"]})]),
                                 [[channel["kind"], "call"]])
        conflict = dict(line, target="https://line.me/R/ti/p/@different")
        self.assertEqual(self.plans([
            (all_records, {}), (all_records, dict(exclude=["line"])),
            (all_records, dict(first="call")), (all_records, dict(noContacts=True)),
            (all_records, dict(restricted=True)), ([call], {}), ([], {}),
            ([line, line, conflict, chat, contact], {}), ([line, conflict, contact], {}),
            ([line, contact], dict(prefer="whatsapp")), ([line, line], {}),
            ([dict(line, verified=False), dict(chat, region="UK"),
              dict(telegram, product="Wrong"), dict(messenger, insurer="Other"), contact], {}),
        ]), [["line", "call"], ["whatsapp", "call"], ["call", "line"], [], [],
             ["call"], [], ["chat"], ["contact"], ["contact"], ["line"], ["contact"]])

    def test_bad_destinations(self):
        bad = [
            "tel:+12025550149", "mailto:help@example.org", "javascript:alert(1)",
            "intent://example.org", "http://example.org", "https://example.org.evil.test",
            "https://example.org/chat?body=private", "https://example.org/chat#secret",
            "https://user@example.org", "https://example.org/redirect/chat",
            "https://example.org/%2Fsecret", "https://example.org/DEMO-118",
            "https://example.org/../chat", "https://example.org/login",
        ]
        records = [dict(kind="chat", target=t) for t in bad]
        records += [dict(kind=k, target=t) for k, t in [
            ("whatsapp", "+12025550149"), ("whatsapp", "https://wa.me/12025550149?text=x"),
            ("whatsapp", "https://wa.me.evil.test/12025550149"),
            ("line", "https://line.me/"), ("messenger", "https://example.org/chat"),
            ("email", "help@example.org?body=x"), ("call", "*123#"), ("unknown", "https://example.org")
        ]]
        self.assertEqual(self.plans([([record], dict(policyNumber="DEMO-118")) for record in records]),
                         [[] for _ in records])

    def test_help_order_and_duplicates(self):
        kinds = "claims roadside towing garages hospitals travel repairs vet policy email website"
        records = [dict(kind=k, target="https://example.org/" + k) for k in kinds.split()]
        records[-2]["target"] = "help@example.org"
        table = self.evaluate("helpByType")
        self.assertEqual(len(table), 15)
        expected = dict(health="hospitals", group="hospitals", accident="hospitals",
                        critical="hospitals", life="policy", savings="policy", compulsory="policy",
                        car="roadside", motorbike="roadside", travel="travel", home="repairs",
                        pet="vet", device="repairs", business="policy", other="policy")
        self.assertEqual(self.plans([(records, dict(type=k)) for k in expected]),
                         [["claims", help_kind, "email", "website"] +
                          ([] if help_kind == "policy" else ["policy"]) for help_kind in expected.values()])
        records[1]["target"] = "https://EXAMPLE.org/claims/"
        self.assertEqual(self.plans([(records, dict(type="car"))])[0][:2], ["claims", "towing"])
        self.assertEqual(self.plans([(records, dict(type="car", first="garages"))])[0][:2],
                         ["garages", "claims"])

    def test_icon_and_label_coverage(self):
        services, paths = self.evaluate("[services,strokes]")
        expected = dict(line="chat", whatsapp="chat", messenger="chat", telegram="chat",
                        chat="chat", contact="book", call="phone", claims="document",
                        roadside="wrench", towing="truck", garages="tools", hospitals="hospital",
                        travel="headset", repairs="tools", vet="paw", email="mail",
                        website="globe", policy="card")
        self.assertEqual({k: v[1] for k, v in services.items()}, expected)
        self.assertEqual(set(paths), set(expected.values()))
        self.assertTrue(all(v[0].strip() for v in services.values()))
        self.assertEqual([services[k][0] for k in ("line", "whatsapp", "messenger", "chat", "contact")],
                         ["LINE", "WhatsApp", "Messenger", "Web chat", "Contact"])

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
