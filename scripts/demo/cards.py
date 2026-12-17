"""Render synthetic detail pages and film artwork using the installed ZIP reference."""
import argparse
from base64 import b64decode, b64encode
from datetime import date
from pathlib import Path
import re
import shutil
from zipfile import ZipFile

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
PACKAGE = HERE.parents[1] / "dist/insurance-card-widget.zip"
# Order is significant for the two README groups.
CARDS = [
    ("health", "health", "Health insurance", "DEMO-789", "2026-12-29", "2027-06-30",
     "284", "Member support", "0151", "hospitals"),
    ("car", "motor", "Car insurance", "AUTO-007418", None, "2027-08-31",
     "1,495", "Roadside help", "0148", "garages"),
    ("travel", "travel", "Travel insurance", "DEMO-204", None, "2026-12-24",
     "129", "Travel assistance", "0111", "travel"),
    ("home", "home", "Home and contents", "DEMO-203", None, "2027-01-31",
     "1,650", "Home assistance", "0162", "repairs")
]


def render_cards(browser, package, images, stage=None):
    images.mkdir(parents=True, exist_ok=True)
    with ZipFile(package) as z:
        def read(name):
            return z.read("insurance-card-widget/" + name)
        template = read("references/template.md").decode().split("```html\n")[1].split("```")[0]
        palettes = {k: [a, b] for k, a, b in re.findall(
            r"\| (\w+) \| (#[A-F0-9]{6})/(#[A-F0-9]{6}) \|", read("references/theme.md").decode())}
        assets = {k: "data:image/png;base64," + b64encode(read(f"assets/{k}.png")).decode()
                  for k in palettes}
    page = browser.new_page(device_scale_factor=3, offline=True)
    page.set_content(template + (HERE / "cards.html").read_text())
    page.evaluate("a=>window.assets=a", assets)
    for kind, motif, label, policy, due, end, paid, service, phone, help_key in CARDS:
        scope = dict(insurer="Demo Mutual", region="US", product=kind)
        host = kind + ".example.org"
        targets = dict(chat=f"https://{host}/chat", call="+1202555" + phone,
                       claims=f"https://{host}/claims", email=f"help@{host}",
                       website=f"https://{host}", **{help_key: f"https://{host}/{help_key}"})
        extra = {"health": ["Cover through", "30 Jun 2027"], "car": ["Vehicle", "Sedan"],
                 "travel": ["Trip", "Single trip"], "home": ["Property", "Apartment"]}
        data = dict(**scope, type=kind, motif=motif, label=label, provider=scope["insurer"],
                    policyNumber=policy, due=due, end=end, hosts=[host], palette=palettes[motif],
                    facts=[["Last paid", "USD " + paid], extra[kind],
                           ["Billing", "Monthly" if due else "Paid in full"]],
                    service=service, number="(202) 555-" + phone,
                    cap=dict(https=True, compose=True, dial=True),
                    candidates=[dict(**scope, kind=k, target=v, verified=True) for k, v in targets.items()])
        days = (date.fromisoformat(due or end) - date(2026, 12, 17)).days
        for style, height in (("card", 738), ("widget", 678), ("film", 364)):
            if style == "card" and kind == "home" or style == "film" and (not stage or kind != "car"):
                continue
            page.set_viewport_size(dict(width=380, height=height))
            event = page.evaluate("draw", [style, data])
            assert event == ("Due" if due else "Cover ends") + f" in {days} days", event
            path = stage / "car.png" if style == "film" else images / f"{style}-{kind}.png"
            page.screenshot(path=path, omit_background=True)
            print(path.name, event, flush=True)
    if stage:
        for motif in assets:
            (stage / f"{motif}.png").write_bytes(b64decode(assets[motif].split(',')[1]))
        return palettes


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--package", type=Path, default=PACKAGE)
    parser.add_argument("--out", type=Path, default=HERE.parents[1] / "docs/images")
    args = parser.parse_args()
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=shutil.which("chromium"))
        render_cards(browser, args.package, args.out)
        browser.close()
