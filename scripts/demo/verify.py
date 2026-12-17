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
TIMES = (0, 1.8, 5.45, 8.45, 13.7, 18.5, 23.45, 26.1, 32.3, 36.8, 40.6, 44.5)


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
    print("Infinite loop with matching first and last RGB frames")
    sheet = Image.new("RGB", (1920, 1440))
    for i, second in enumerate(TIMES):
        raw = sp.check_output([
            "ffmpeg", "-v", "error", "-ss", str(second), "-i", MOVIE, "-frames:v", "1",
            "-vf", "scale=640:360:flags=lanczos", "-f", "image2pipe", "-c:v", "png", "-"])
        sheet.paste(Image.open(io.BytesIO(raw)), (640 * (i % 3), 360 * (i // 3)))
    sheet.save(output, quality=96)
    print(output)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path, help="Review sheet path, e.g. /tmp/preview.jpg")
    review(parser.parse_args().output)
