# Contributing

Thank you for helping. The most useful contribution is an insurer with checked contacts.

**Never include a real policy, name or policy number** in an issue, pull request or screenshot.

## Add or update an insurer

1. Open `plugins/insurance-card-widget/skills/insurance-card-widget/references/insurers.md`.
2. Copy an existing section. Fill in the country, the policy types, and today's date as `Checked`.
3. Take every contact from the insurer's official website, and put that page in `Source`. If a contact comes from somewhere else, say where.
4. Open each link and call or message each channel if you can. A wrong emergency number is the worst mistake this project can make.
5. Write "Not found" rather than guess.
6. Add the insurer to the table in `README.md`.

Don't add logos, campaign photos or copied card designs.

## Add a policy type

Add a row to `references/policy-types.md` and to the table in `README.md`.

## Before you open a pull request

```bash
claude plugin validate .
./scripts/package.sh
```

The script rebuilds `dist/insurance-card-widget.zip` from the skill folder.
