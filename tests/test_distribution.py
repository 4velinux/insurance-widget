"""Offline distribution checks. These don't exercise Claude or a device."""
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
NAME = "insurance-card-widget"
PLUGIN = ROOT / "plugins" / NAME
SOURCE = PLUGIN / "skills" / NAME
ZIP = ROOT / "dist" / f"{NAME}.zip"


def luminance(rgb):
    def linear(channel):
        c = channel / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return sum(weight * linear(channel) for weight, channel in
               zip((0.2126, 0.7152, 0.0722), bytes.fromhex(rgb)))


class Distribution(unittest.TestCase):
    def test_install_identity(self):
        market = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        plugin = json.loads((PLUGIN / ".claude-plugin/plugin.json").read_text())
        entry, = market["plugins"]
        self.assertNotIn("icon", plugin)
        self.assertNotIn("icon", entry)
        self.assertEqual(ROOT / entry["source"], PLUGIN)
        self.assertEqual(entry["name"], plugin["name"])
        self.assertEqual(plugin["name"], NAME)
        readme = (ROOT / "README.md").read_text()
        self.assertIn(f'claude plugin install {NAME}@{market["name"]}', readme)
        self.assertIn(f'/{NAME}:{NAME}', readme)
        self.assertIn(f'({plugin["repository"]}/issues)', readme)

    def test_upload_tree_and_bytes(self):
        expected = {f"{NAME}/{p.relative_to(SOURCE).as_posix()}": p.read_bytes()
                    for p in SOURCE.rglob("*") if p.is_file()}
        with ZipFile(ZIP) as archive:
            self.assertIsNone(archive.testzip())
            self.assertCountEqual(archive.namelist(), list(expected))
            for name, data in expected.items():
                self.assertEqual(archive.read(name), data, name)
            header, body = archive.read(f"{NAME}/SKILL.md").decode().split("---\n")[1:3]
            fields = dict(line.split(": ", 1) for line in header.splitlines())
            self.assertEqual(set(fields), {"name", "description"})
            self.assertEqual(fields["name"], NAME)
            self.assertTrue(0 < len(fields["description"]) <= 1024)
            for name in expected:
                if name.endswith(".md") and name != f"{NAME}/SKILL.md":
                    self.assertIn(f'({name.split("/", 1)[1]})', body)

    def test_relative_links(self):
        for base in (ROOT, PLUGIN, SOURCE, SOURCE / "references", ROOT / "docs"):
            for page in base.glob("*.md"):
                for link in re.findall(r'\]\(([^)]+)\)', page.read_text()):
                    if link.startswith(("https://", "#")):
                        continue
                    target = page.parent / link.split("#", 1)[0]
                    self.assertTrue(target.is_file(), f"{page.name}: {link}")

    def test_solid_contrast(self):
        guide = (SOURCE / "references/design.md").read_text()
        fg, bg, ratio = re.search(
            r'#([A-F0-9]{6}) on #([A-F0-9]{6}).*?\(([\d.]+):1\)', guide
        ).groups()
        dark, light = sorted(map(luminance, (fg, bg)))
        measured = (light + 0.05) / (dark + 0.05)
        self.assertGreaterEqual(measured, 4.5)
        self.assertEqual(round(measured, 2), float(ratio))

    def test_clean_build_and_failure_preserves_archive(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "test checkout"
            source = root / SOURCE.relative_to(ROOT)
            shutil.copytree(SOURCE, source)
            shutil.copytree(ROOT / "scripts", root / "scripts")
            # Restrict PATH to the three commands the wrapper needs, without zip.
            for command in ("sh", "dirname", "python3"):
                (root / command).symlink_to(shutil.which(command))

            def build():
                return subprocess.run([root / "scripts/package.sh"], cwd=tmp,
                                      env={"PATH": str(root)}, capture_output=True)

            (source / "scratch.md").write_text("synthetic local note")
            result = build()
            self.assertEqual(result.returncode, 0, result.stderr)
            built = root / ZIP.relative_to(ROOT)
            original = ZIP.read_bytes()
            self.assertEqual(built.read_bytes(), original)
            skill = source / "SKILL.md"
            skill.chmod(0o600)
            os.utime(skill, (1, 1))
            self.assertEqual(build().returncode, 0)
            self.assertEqual(built.read_bytes(), original)
            skill.unlink()
            skill.symlink_to(source / "scratch.md")
            self.assertNotEqual(build().returncode, 0)
            self.assertEqual(built.read_bytes(), original)
            skill.unlink()
            self.assertNotEqual(build().returncode, 0)
            self.assertEqual(built.read_bytes(), original)


if __name__ == "__main__":
    unittest.main()
