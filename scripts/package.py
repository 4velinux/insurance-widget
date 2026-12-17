"""Build a reproducible, offline Claude skill ZIP."""
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = "insurance-card-widget"
SOURCE = ROOT / "plugins" / NAME / "skills" / NAME
OUTPUT = ROOT / "dist" / f"{NAME}.zip"
# Explicitly exclude local notes, credentials, test fixtures and tooling.
FILES = ("SKILL.md", "references/design.md", "references/insurers.md",
         "references/policy-types.md", "references/theme.md", "references/template.md",
         "assets/motor.png", "assets/health.png", "assets/travel.png",
         "assets/home.png", "assets/other.png", "assets/life.png",
         "assets/motorcycle.png", "assets/pet.png", "assets/business.png")


def main():
    OUTPUT.parent.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=OUTPUT.parent) as tmp:
        archive = Path(tmp) / OUTPUT.name
        with ZipFile(archive, "w") as package:
            for name in FILES:
                source = SOURCE / name
                if source.is_symlink() or source.resolve() != source:
                    raise SystemExit(f"Refusing symbolic link in {source}")
                # ZipInfo defaults to a fixed 1980 timestamp and no compression.
                entry = ZipInfo(f"{NAME}/{name}")
                entry.create_system = 3
                entry.external_attr = 0o100644 << 16
                package.writestr(entry, source.read_bytes())
        archive.replace(OUTPUT)
    print(f"Built {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
