"""Offline synthetic regression and preview of the actual uploaded reference."""
from pathlib import Path
from shutil import which
from zipfile import ZipFile

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
SIZES = dict(wide=175, medium=270, square=364, tall=645)
DATA = dict(provider="Demo Mutual", label="Car insurance", motif="motor",
            due="2027-01-10", end="2027-09-30",
            facts=[["Policy", "•••482"], ["Paid", "THB 6,200"],
                   ["Cover through", "30 Sep 2027"], ["Billing", "Quarterly"]],
            contacts=[["Claims phone", "+1 202 555 0149"], ["Roadside", "+1 202 555 0176"],
                      ["Claims email", "help@example.org"], ["Service desk", "08:00–18:00"]],
            claims="Claims page", secondary="Find a garage")


def main():
    with ZipFile(ROOT / "dist/insurance-card-widget.zip") as package:
        template = package.read("insurance-card-widget/references/template.md").decode()
    html = template.split("```html\n")[1].split("```")[0]
    with sync_playwright() as api:
        browser = api.chromium.launch(executable_path=which("chromium"))
        page = browser.new_page(device_scale_factor=2, offline=True)
        requests = []
        page.on("request", lambda request: requests.append(request.url))
        page.set_content("""<style>body{margin:0}main{width:100vw;height:100vh}</style>
                            <main></main>""" + html)
        page.evaluate("""data=>{
          window.data=data
          data.theme=resolveTheme('#003B71','#FF5011')
          window.render=d=>paint(document.querySelector('main'),d,new Date(2026,11,17),
                                 key=>window.action=key)
        }""", DATA)
        root = page.locator("main")
        for name, height in SIZES.items():
            page.set_viewport_size(dict(width=380, height=height))
            assert page.evaluate("render(data)"), name
            assert "Due in 24 days" in root.inner_text() and "10 Jan 2027" in root.inner_text()
            assert root.locator("svg").count() == 1
            assert root.locator(".facts").count() == int(name != "wide"), name
            assert "•••482" in root.inner_text()
            if name != "wide":
                assert "30 Sep 2027" in root.inner_text() and "THB 6,200" in root.inner_text()
            if name in ("square", "tall"):
                assert root.locator(".row").count() >= 1
                assert root.locator(".second").count() == 1
            root.locator("button").first.click()
            assert page.evaluate("action") == "claims"
            page.screenshot(path=ROOT / f"docs/images/sim-{name}.png", omit_background=True)
            print(name, root.inner_text().splitlines())
            assert page.evaluate("render({...data,restricted:true})")
            assert root.inner_text().splitlines() == ["Reminder", "24 days"]
            assert "003B71" not in root.inner_html() and root.locator("svg,button").count() == 0
            assert page.evaluate("render({label:'Reminder',theme:resolveTheme('#00564F','#91EBD6')})")
            assert root.locator("button,section").count() == 0
        for width, height in [(320, 275), (380, 364), (380, 645), (380, 175), (380, 364)]:
            page.set_viewport_size(dict(width=width, height=height))
            page.evaluate("document.documentElement.style.fontSize='125%'")
            ok = page.evaluate("render(data)")
            assert ok or (height == 175 and root.inner_text() == "")
            if ok:
                assert root.evaluate("e=>e.scrollHeight<=e.clientHeight && e.scrollWidth<=e.clientWidth")
                assert root.locator("button").count() and "10 Jan 2027" in root.inner_text()
        assert page.evaluate("""render({...data,claims:null,secondary:null,claimsTextFirst:true,
                                 label:'<svg onload=alert(1)>'})""")
        assert "<svg onload" in root.inner_text() and "Claims phone" in root.inner_text()
        assert not root.locator("button,[onload]").count()
        assert page.evaluate("render({...data,due:'2026-12-17',motif:'home',theme:resolveTheme('#00564F','#91EBD6')})")
        assert "Due today" in root.inner_text()
        assert root.evaluate("e=>getComputedStyle(e).backgroundColor") == "rgb(0, 86, 79)"
        page.set_viewport_size(dict(width=380, height=175))
        page.evaluate("document.documentElement.style.fontSize='100%'")
        assert page.evaluate("render(data)")
        assert root.locator("svg").count() == 1 and "•••482" in root.inner_text()
        assert root.evaluate("e=>getComputedStyle(e).backgroundColor") == "rgb(0, 59, 113)"
        assert not requests, requests
        browser.close()


if __name__ == "__main__":
    main()
