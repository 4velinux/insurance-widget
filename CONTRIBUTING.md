# Contributing

Use synthetic examples only in tests, issues, pull requests, screenshots and demos. Never post a real policy, personal data, tokens or private links.

## Add a source or policy type

- In [insurer sources](plugins/insurance-card-widget/skills/insurance-card-widget/references/insurers.md), link to an official public HTTPS page. Note the country, carrier, service and possible confusion with a different insurer. Leave out stored contact numbers and shortened links. Never place a test call to an emergency line.
- In [policy types](plugins/insurance-card-widget/skills/insurance-card-widget/references/policy-types.md), choose an optional low-risk fact and an original illustration. Avoid logos and campaign artwork.
- Keep the default path usable with typed fields, no contacts and no external services beyond Claude. Revisit the [synthetic cases](docs/verification.md) after changing the flow.

## Local checks

Use a POSIX shell, Python 3.9+ with its standard library and Claude Code for manifest checks. There is no zip CLI dependency.

```sh
claude plugin validate --strict .
claude plugin validate --strict plugins/insurance-card-widget
./scripts/package.sh
python3 -B -m unittest discover -s tests -v
git diff --check
```

The packager replaces the ZIP only after a successful build. Commit the rebuilt `dist/insurance-card-widget.zip` alongside skill edits. If adding a reference, link it from the skill and include it in the explicit file list in `scripts/package.py`. The ZIP includes the six skill Markdown files and nine approved PNGs. Keep the source sheet, gallery, manifests and tooling out of it. Edit the vector paths in the [template](plugins/insurance-card-widget/skills/insurance-card-widget/references/template.md) and regenerate all nine transparent PNGs with `node scripts/art/render.mjs` before packaging (Node.js 22+ and rsvg-convert, reviewed with librsvg 2.63.5). Keep the inset clear, use tapered fills and check the openings on light and dark fields. The original sheet is retained only for visual reference.


Node.js 22+ runs the packaged policy display, date and color tests (skipped if Node is missing). To regenerate the four synthetic sizes, category galleries and a long-number screenshot and exercise responsive fit, run `python3 scripts/preview.py` after packaging with Playwright for Python and Chromium on PATH. This uses the HTML reference from the ZIP offline. Use `python3 scripts/preview.py --review /tmp/insurance-actions` to put all outputs outside the repository, including the action and fallback examples. Keep the custom marketplace manifest free of Directory-only fields such as `icon`. See [demo sources](scripts/demo/SOURCES.md) for historical still and motion regeneration. Keep real screenshots, policies and credentials out of the repository. Read the [Directory limitations](docs/verification.md#directory-readiness) before considering submission.
