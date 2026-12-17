"""Decode the demo, check timing and the loop seam, then make a review sheet."""
import argparse
import io
import json
from pathlib import Path
import subprocess as sp

from PIL import Image, ImageChops

DOCS = Path(__file__).resolve().parents[2] / "docs"
MOVIE = DOCS / "demo.mp4"
LOOP = DOCS / "images/demo.gif"
TIMES = (0, 1.8, 6.1, 9.8, 14.8, 19.6, 24.4, 27.3, 33.1, 36, 38.8, 44.5)


def check(path, expected):
    fields = "codec_name,width,height,duration,nb_frames"
    report = json.loads(sp.check_output([
        "ffprobe", "-v", "error", "-show_entries", "stream=" + fields, "-of", "json", path]))
    stream, = report["streams"]  # exactly one stream, no audio
    actual = tuple(stream[key] for key in fields.split(","))
    if actual != expected:
        raise ValueError(f"{path}: expected {expected}, got {actual}")
    sp.run(["ffmpeg", "-v", "error", "-xerror", "-nostdin", "-i", path, "-f", "null", "-"],
           check=True)
    print(path.name, path.stat().st_size, "bytes", stream)


def still_sheet(output, names, width, height, columns):
    rows = (len(names) + columns - 1) // columns
    sheet = Image.new("RGB", (width * columns, height * rows), "white")
    for i, name in enumerate(names):
        if not name:
            continue
        with Image.open(DOCS / "images" / (name + ".png")) as im:
            im.thumbnail((width - 12, height - 12), Image.Resampling.LANCZOS)
            x = width * (i % columns) + (width - im.width) // 2
            y = height * (i // columns) + (height - im.height) // 2
            sheet.paste(im, (x, y), im.getchannel("A") if "A" in im.getbands() else None)
    sheet.save(output, quality=96)
    print(output)


def review(output):
    check(MOVIE, ("h264", 1920, 1080, "45.000000", "1350"))
    check(LOOP, ("gif", 960, 540, "18.000000", "270"))
    with Image.open(LOOP) as gif:
        if gif.info.get("loop") != 0:
            raise ValueError("Expected an infinite loop")
        opening = gif.convert("RGB")
        gif.seek(gif.n_frames - 1)
        if ImageChops.difference(opening, gif.convert("RGB")).getbbox():
            raise ValueError("The GIF endpoints differ")
        loop_sheet = Image.new("RGB", (1920, 1620))
        for i, frame in enumerate([0, 80, 140, 175, 220, 269]):
            gif.seek(frame)
            loop_sheet.paste(gif.convert("RGB"), (960 * (i % 2), 540 * (i // 2)))
        loop_sheet.save(output.with_stem(output.stem + "-loop"), quality=96)
    print("Infinite loop with matching first and last RGB frames")
    sheet = Image.new("RGB", (1920, 1440))
    for i, second in enumerate(TIMES):
        raw = sp.check_output([
            "ffmpeg", "-v", "error", "-ss", str(second), "-i", MOVIE, "-frames:v", "1",
            "-vf", "scale=640:360:flags=lanczos", "-f", "image2pipe", "-c:v", "png", "-"])
        sheet.paste(Image.open(io.BytesIO(raw)), (640 * (i % 3), 360 * (i // 3)))
    sheet.save(output, quality=96)
    print(output)
    still_sheet(output.with_stem(output.stem + "-cards"),
                ["card-car", "card-health", "card-travel", None, "widget-car",
                 "widget-health", "widget-travel", "widget-home"], 396, 752, 4)
    still_sheet(output.with_stem(output.stem + "-sizes"),
                ["sim-wide", "sim-medium", "sim-long", "sim-square", "sim-tall"], 520, 878, 3)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path, help="Review sheet path, e.g. /tmp/preview.jpg")
    review(parser.parse_args().output)
