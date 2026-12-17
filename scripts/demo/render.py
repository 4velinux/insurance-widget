"""Offline 16:9 render. See SOURCES.md for assets, dependencies and usage."""
import argparse
from pathlib import Path
import re
import shutil
import subprocess as sp
import sys
from tempfile import TemporaryDirectory

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OLD = "01a2a42b7ffa8dea1e94ca68cd5f9a4eb09167af1c12720334773f11bdff54ac"
FF = ["ffmpeg", "-nostdin", "-loglevel", "error", "-y"]


def prepare(folder, kit, logo, original):
    index = folder / "index.html"
    index.touch()
    sp.run([sys.executable, "-B", kit / "hyperframes/install.py", folder,
            "--theme", "ink-violet", "--size", "1920x1080"], check=True, stdout=sp.DEVNULL)
    # Use the installed landscape frame and byline unchanged, without the timeline wrappers.
    html = (HERE / "index.html").read_text()
    for layer in ["frame", "byline"]:
        template = (folder / f"compositions/pedro-{layer}.html").read_text()
        body = template.split("<template>")[1].split("<script>")[0]
        html = html.replace(f"<!-- {layer} -->", body)
    icons = kit / "icons/lucide"
    html = re.sub(r"@([a-z-]+)@", lambda m: (logo if m[1] == "claude" else
                  icons / (m[1] + ".svg")).read_text(), html)
    index.write_text(html)
    shutil.copy(HERE / "motion.js", folder)
    shutil.copy(HERE / "type-art.png", folder)
    # Remove the old widget before any browser frame can reference it.
    # Preserve just the illustrated phone frame, clock and wallpaper.
    old = original or folder / "original.mp4"
    if original is None:
        with old.open("wb") as stream:
            sp.run(["git", "show", OLD + ":docs/demo.mp4"], cwd=ROOT, stdout=stream, check=True)
    sp.run(FF + ["-ss", "45", "-i", old, "-frames:v", "1", "-vf",
                 "crop=414:868:900:96,drawbox=14:132:386:400:0xF3EFFB:t=fill",
                 folder / "phone.png"], check=True)
    for name, x, y in [("art", 99, 67), ("travel", 631, 313), ("home", 897, 313)]:
        sp.run(FF + ["-i", HERE / "type-art.png", "-frames:v", "1", "-vf",
                     f"crop=148:146:{x}:{y}", folder / f"{name}.png"], check=True)
    return index


def capture(page, folder, kind):
    short = kind == "loop"
    rate = 15 if short else 30
    size = "960:540" if short else "1920:1080"
    duration = page.evaluate("setup", short)
    page.evaluate("document.fonts.ready")
    out = folder / (kind + ".mp4")
    # Lossless RGB intermediate keeps type edges intact for GIF palette reduction.
    encode = ["-c:v", "libx264rgb", "-crf", "0"] if short else [
        "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p",
        "-colorspace", "bt709", "-color_trc", "bt709", "-color_primaries", "bt709",
        "-movflags", "+faststart"]
    scale = f"scale={size}:flags=lanczos:out_color_matrix=bt709"
    with sp.Popen(FF + ["-f", "image2pipe", "-framerate", str(rate), "-i", "-",
                        "-vf", scale, *encode, "-threads", "6", out], stdin=sp.PIPE) as enc:
        for i in range(round(duration * rate)):
            changed = page.evaluate("seek", i / rate)
            if changed or i == 0:
                frame = page.screenshot()
            enc.stdin.write(frame)
    if enc.returncode:
        raise RuntimeError(f"{kind} encode failed")
    print(kind, round(duration, 2), "seconds", flush=True)
    return out


def render(args, folder):
    index = prepare(folder, args.kit.resolve(), args.logo.resolve(), args.original)
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=shutil.which("chromium"))
        page = browser.new_page(viewport={"width": 1920, "height": 1080})
        page.goto(index.as_uri())
        page.evaluate("document.fonts.ready")
        assert page.evaluate("document.fonts.check('760 72px Inter')")
        if args.preview:
            for short in [True, False]:
                page.evaluate("setup", short)
                for i, t in enumerate(page.evaluate("samples()")):
                    page.evaluate("seek", t)
                    page.screenshot(path=args.out / f"{'loop' if short else 'film'}-{i:02}.png")
        else:
            images = args.out / "images"
            images.mkdir(exist_ok=True)
            loop = capture(page, folder, "loop")
            sp.run(FF + ["-i", loop, "-filter_complex",
                        "split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=none:diff_mode=rectangle",
                        "-loop", "0", images / "demo.gif"], check=True)
            film = capture(page, folder, "film")
            sp.run(FF + ["-i", film, "-frames:v", "1", "-q:v", "2", images / "demo-poster.jpg"], check=True)
            shutil.copy(film, args.out / "demo.mp4")
        # Reload for each independent still to avoid carrying animation state.
        images = args.out / "images"
        images.mkdir(exist_ok=True)
        for name, height in (("hero", 1080), ("tap", 1080), ("types", 592)):
            page.reload()
            page.evaluate("setup", False)
            page.evaluate("still", name)
            page.screenshot(path=images / f"{name}.png", clip={
                "x": 0, "y": 0, "width": page.viewport_size["width"], "height": height})
        browser.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--kit", type=Path, required=True)
    ap.add_argument("--logo", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--original", type=Path)
    ap.add_argument("--preview", action="store_true")
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as tmp:
        render(args, Path(tmp))
