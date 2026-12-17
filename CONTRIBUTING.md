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
claude plugin validate --strict --profile directory plugins/insurance-card-widget
./scripts/package.sh
python3 -B -m unittest discover -s tests -v
git diff --check
```

The packager replaces the ZIP only after a successful build. Commit the rebuilt `dist/insurance-card-widget.zip` alongside skill edits. If adding a reference, link it from the skill and include it in the explicit file list in `scripts/package.py`. Keep the skill upload Markdown-only. The ZIP holds the skill directory, not the plugin manifests, tests or media.


Node.js 22+ runs the packaged date and color tests (skipped if Node is missing). To regenerate the four synthetic screenshots and exercise responsive fit, run `python3 scripts/preview.py` after packaging with Playwright for Python and Chromium on PATH. This uses the HTML reference from the ZIP offline. Keep real screenshots, policies and credentials out of the repository. Read the [Directory limitations](docs/verification.md#directory-readiness) before considering submission.
