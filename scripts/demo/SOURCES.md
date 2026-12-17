# Insurance Card Widget demo · 0.6.0

The film opens with a breakdown and the two questions a driver needs answered. The example uses Demo Mutual, policy AUTO-007418, roadside help (202) 555-0148 and cover through 31 August 2027. **All details are fictional. Do not dial.** The stills and animations illustrate the layout when matching contacts are available. A real lookup should leave unverifiable contacts off the card.

## Build locally

Use a trusted checkout with the 0.6.0 large-card correction. The ZIP used for these renders has SHA-256 `bf0f576642b8cfc7558277239bb502e917308bfd23f23e5b598e8075962ec805`. The examples run locally in Chromium. They need no policy files, login, network access or phone. The rendering callback for illustrated actions does nothing.

The build used Python 3.12, Playwright 1.66, Chromium 159 on PATH, Pillow and FFmpeg 9.1 with FFprobe, libx264 and libx264rgb. For the film and branded stills, provide Pedro’s local themes directory, including its portrait dependency, and the Claude SVG from Simple Icons. The portrait and brand source files stay outside the repository. The seven cards and the simulations can be built independently without those inputs.

From the repository root, with the Python environment active, run these commands.

```sh
# Render the simulations and copy just the README assets.
review=$(mktemp -d)
python scripts/preview.py --review "$review"
cp "$review"/gallery-*.png "$review"/sim-*.png docs/images/

# Render just the three expanded and four large examples, or skip to the full build.
sh scripts/demo/gallery.sh

# Preview one frame per scene, then build the complete demo including the seven cards.
python -B scripts/demo/render.py --kit "$BRAND_THEMES" --logo "$CLAUDE_SVG" --preview --out "$review/stills"
python -B scripts/demo/render.py --kit "$BRAND_THEMES" --logo "$CLAUDE_SVG" --out docs
python scripts/demo/verify.py "$review/film.jpg"
```

The renderer and gallery script also accept `--package /path/to/insurance-card-widget.zip` for an isolated build. Use a matching preview script and ZIP for the simulations. The verifier decodes both movies, checks their durations, frame counts, sizes, single video streams and GIF loop, and writes film, loop, card and size contact sheets. Compare settled text and digits visually as well as with English OCR. Rasterization and codec versions can affect byte counts.

## Sources and layout

- [The packaged template](../../plugins/insurance-card-widget/skills/insurance-card-widget/references/template.md) supplies the layout, date logic, service selection, labels and line icons. [Theme inputs](../../plugins/insurance-card-widget/skills/insurance-card-widget/references/theme.md) supply local saturated fields and accents. The nine transparent symbols come from [the skill assets](../../plugins/insurance-card-widget/skills/insurance-card-widget/assets). No provider identity or colors were researched for this illustration.
- [cards.py](cards.py) and [cards.html](cards.html) run the ZIP reference with synthetic service records standing in for verified matches. They check the assistance digits before formatting the US number locally and naming the service. The film uses a 380 × 364 layout with four actions. The three 380 × 738 expanded views list facts in rows. The four 380 × 678 large views use a two-column grid. Both groups add full contact details to six labeled rows and show the phone digits alongside Call assistance. These are private design examples, without a dialer or navigation.
- [The regression renderer](../preview.py) independently generates the size and category simulations, including the long wrapping number and alternate vector path tests. Its car fixture is DEMO-118 with the separate example number +12025550149. Some sizes drop details. The compact layout shows the assistance digits with one chat action. The medium example has a Call action. Square and tall examples show both the digits and Call.
- [index.html](index.html) and [motion.js](motion.js) use the Ink Violet landscape frame for a product demo. The white tile, Inter type (OFL), lime highlight, byline and Lucide icons come from Pedro’s kit. The Claude mark from Simple Icons (CC0) appears outside the widget. Product marks belong to their owners. The email subjects are invented. The checklist summarizes the [combined review and optional contact check](../../plugins/insurance-card-widget/skills/insurance-card-widget/SKILL.md). No mailbox access, live verification or device capture is depicted.

## Timing

The two duration columns in the scene list count 0.6-second beats. Zero skips a scene. The loop returns to the opening question. The poster uses the settled opening at 2.5 seconds.

| Film start | Scene |
| --- | --- |
| 0 s | A breakdown, the roadside question and the card |
| 3.6 s | Search through six months of email |
| 6.6 s | Enlarge both numbers |
| 10.8 s | Ask Claude at home and consider cloud processing |
| 15.6 s | Review the private fields, visibility, contact lookup and local colors together |
| 21 s | Compare the official service, number and hours with the policy |
| 25.8 s | Highlight Web chat when verified messaging is available |
| 30 s | Choose a large private layout and check the fit |
| 34.2 s | Read the roadside line, then the policy number |
| 39.6 s | Return to the card before the next drive |

## Media review, 17 December 2026

- From the fixed local calendar date, the car has 257 days until 31 August 2027. Health is due in 12 days, travel ends in 7 days and home ends in 45 days. The independent gallery and size fixtures are due in 24 days on 10 January 2027. Payment amounts are previous payments.
- Silent H.264, 1920 × 1080, 1,350 frames at 30 fps, 45 seconds, 7,614,347 bytes. Infinite GIF, 960 × 540, 270 frames, 18 seconds, 3,527,926 bytes. Both decoded through the last frame. The first and last GIF frames have identical RGB pixels. Read holds allow time for the prompt, privacy review, official listing checks and both numbers.
- English OCR recovered the full policy and phone values in all seven standalone cards and the enlarged roadside example. Visual review covered the byline, opening, highlighted actions, text wrapping and transitions. OCR can miss small labels and reversed text. The reference checks also cover scroll bounds, button sizes, silhouette openings and alternate artwork paths.
- Calculated WCAG contrast for the four detailed examples ranges from 8.43:1 to 9.53:1 on the fields and 11.46:1 to 16.08:1 on the primary buttons. White on the facts surface measures 18.25:1. The smallest tested text pair among the separate size and category palettes is 6.41:1. Ink on lime measures 16.74:1 and white on the green review tick measures 5.31:1. These calculations cover solid design colors at rest. Device scaling, color overrides and host capabilities can change the result.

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
