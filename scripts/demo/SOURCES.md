# Insurance card demo

The 45-second film and 18-second loop share the artwork in `index.html` and the scene list in `motion.js`. Each beat lasts 0.6 seconds. The second and third columns set film and loop lengths in beats. Zero skips a shot. Read holds let viewers check the numbers, cloud notice and setup instructions. Both exports are silent.

## Build locally

Use Python 3.12 with Playwright 1.66, Chromium on PATH and FFmpeg with libx264. The review script also needs FFprobe and Pillow. The renderer uses a temporary directory for the brand installation and the original phone image. Supply Pedro’s local brand kit and the monochrome Claude SVG from Simple Icons. The kit needs access to the portrait referenced by its theme file. Neither the standalone portrait nor local paths are bundled here.

```sh
python scripts/demo/render.py --kit "$BRAND_THEMES" --logo "$CLAUDE_SVG" --preview --out /tmp/card-preview
python scripts/demo/render.py --kit "$BRAND_THEMES" --logo "$CLAUDE_SVG" --out docs
python scripts/demo/verify.py /tmp/card-review.jpg
```

The second command replaces `docs/demo.mp4` and five files in `docs/images` (loop, poster, hero, types and contact example). It leaves the seven README gallery images intact. The third command decodes both animations, checks stream counts and loop continuity, and writes a review sheet. For a shallow clone, pass `--original /path/to/original-demo.mp4` with the original 57-second demo. Otherwise the script extracts it from the initial commit. Supply only trusted local artwork. The renderer needs no policy file, Claude login or network access.

## Shot sources

| Film start (s) | What appears | Source |
| --- | --- | --- |
| 0 | Payment due at a glance | Synthetic figures from the initial demo. On 17 December 2026, 29 December is 12 days away, so the status is “Due soon”. |
| 3 | Old inbox search | Invented subjects and filenames. No mailbox connection. |
| 6 | Pick a device and consider visibility | [Android](https://support.claude.com/en/articles/18999073-make-your-own-home-screen-widgets-with-claude-for-android) and [Apple](https://support.claude.com/en/articles/18999074-make-your-own-home-screen-widgets-with-claude-for-ios) widget guidance. This example chooses the Android Home Screen only. |
| 10.2 | Remove private details | Labels and empty rectangles illustrate removed fields. No text lies underneath them. |
| 14.4 | Share only the redacted copy | Project privacy guidance and [Claude widget eligibility](https://support.claude.com/en/articles/18999073-make-your-own-home-screen-widgets-with-claude-for-android). |
| 19.2 | Approve the displayed fields | First confirmation. Compare dates and confirmed amount paid with the policy. The user separately supplies and approves the fictional policy number DEMO-789 for a large Home Screen widget. |
| 24 | Choose whether to allow a lookup | Public search is optional. Only insurer, country and service are needed to find the website. |
| 28.2 | Approve just the official website | Second confirmation. “Insurer website” illustrates a button label. No live link or verification result is shown. Check the legal entity, domain and service again for each policy. |
| 33 | Review access and add the widget | [Android setup from chat](https://support.claude.com/en/articles/18999073-make-your-own-home-screen-widgets-with-claude-for-android). Phone shell from 45 seconds into the original demo. The renderer removes the earlier card before compositing. |
| 37.8 | Enlarge the payment date | The same panel also shows amount paid and cover end. |
| 41.4 | Return to the finished card | The loop returns to the exact opening frame. |

All interactions and policy details are fictional. No device test or live policy processing is shown.

### README galleries

The expanded cards (`card-*.png`) use the three right-hand panels of `docs/images/tap.png` from commit `01a2a42`. The large widgets (`widget-*.png`) keep the illustrated headers, countdowns and two-column details from the four original widgets based on `docs/images/cards.png` in `01a2a42`. Four labeled contact rows and two policy actions replace the shortcut buttons. These are standalone stills with neutral labels, full DEMO policy numbers and masked plates, fictional contact details and a generic property description. The contact rows and actions illustrate the design only.

Run `sh scripts/demo/gallery.sh` from the repository root with Git history through public commit `2f03094`, ImageMagick 7, fontconfig and Noto Sans SemiBold. It typesets the seven fictional values using that commit’s public PNGs, retaining all other fields. To reproduce the responsive simulations, follow [Local checks](../../CONTRIBUTING.md#local-checks).

On 17 December 2026, the health payment is due in 12 days, car renewal in 78 days and home renewal in 45 days. Travel cover ends in 7 days. The amounts are previous payments.

### Artwork

The original category artwork is preserved in `type-art.png`. The renderer uses its icon regions with new solid-backed captions. The landscape frame, byline, Inter (OFL), ink violet palette and Lucide icons come from the brand kit. The Claude mark is from Simple Icons (CC0) and appears outside the widget. Product marks belong to their owners.

## Lucide notice

ISC License

Copyright (c) for portions of Lucide are held by Cole Bemis 2013-2022 as part of Feather (MIT). All other copyright (c) for Lucide are held by Lucide Contributors 2022.

Permission to use, copy, modify, and/or distribute this software for any
purpose with or without fee is hereby granted, provided that the above
copyright notice and this permission notice appear in all copies.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES
WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF
MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR
ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES
WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN
ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF
OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.

## Media review, 17 December 2026

- The original MP4 was 57 seconds with no audio stream. The new silent H.264 export is 1,350 frames at 30 fps, 1920 × 1080. The GIF is 270 frames at 15 fps, 960 × 540. Both decoded through the last frame. The GIF loops indefinitely and its first and last decoded RGB frames match pixel for pixel.
- Visual and English OCR checks covered the repository stills, poster and sampled animation frames. The policy numbers are fictional DEMO strings. Plates and contact examples in the galleries remain obscured. The film shows the full sample number and Pedro’s byline. The checks sample frames and cannot independently establish provenance.
- The text uses solid backgrounds. Calculated white contrast on the health, travel and home panels is 8.37:1, 14.39:1 and 9.85:1 respectively. Ink on lime measures 16.74:1, muted on white 9.14:1 and violet on tint 6.24:1. The white confirmation tick on green measures 5.31:1. These are design calculations for settled frames. Device contrast, scaling and truncation still need testing.
- The small phone demonstrates placement. The enlarged view carries the payment and cover details. Read holds let viewers check the cloud disclosure, field approvals, lookup decision, website, screen visibility and device access. No live phone or Claude account was used.
