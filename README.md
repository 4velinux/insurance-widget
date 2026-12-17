# Insurance card widget

Turn an insurance policy into a practical home screen card, with Claude. It works with any insurer.

![Three insurance cards for travel, home and car](docs/images/hero.png)

Each card shows the product name, policy number, due date and amount paid. The insurer's phone, LINE, email and website are one tap away.

> **Status: beta.** The images and video are design previews with sample data. The skill hasn't been tested on a range of real policies and phones yet. Reports are welcome in [issues](../../issues).

## See it work

![Animated demo: share a policy, check the details, check the links, add the widget](docs/images/demo.gif)

[Watch the full demo video (57 seconds, no sound)](docs/demo.mp4)

## What you need

- A Claude Pro, Max or Ultra plan. Home screen widgets are in beta on these plans.
- The latest Claude app on Android 12 or later, or iOS 26.4 or later.
- Your policy as a PDF, email, photo or text.

## Install

**From this repository**

1. In Claude on the web or desktop, open **Plugins** from the sidebar, or go to [claude.ai/plugins](https://claude.ai/plugins).
2. Choose **Add**, then **Add marketplace**.
3. Enter `4velinux/insurance-widget`.
4. Open **insurance-card-widget** and add it.

The skill is then available in your chats on web, desktop and mobile.

**As a single skill**

Download [`insurance-card-widget.zip`](dist/insurance-card-widget.zip) and upload it as a skill in Claude.

**In Claude Code**

```bash
claude plugin marketplace add 4velinux/insurance-widget
claude plugin install insurance-card-widget@insurance-card-widget-marketplace
```

Claude Code can load the skill, but widgets are made in the Claude app.

## Use it

1. Start a chat in the Claude app and attach your policy, or paste the text.
2. Ask: **"Make an insurance card widget for my Android phone"** (or iPhone).
3. **Check the details.** Claude shows every field and where it found it. Correct anything that's wrong.
4. **Check the links.** Claude shows every link and number with its source. Open each one, and compare the emergency number with your policy.
5. Claude builds the widget. Add it to your home screen from the Claude app.

Nothing is built until you confirm both the details and the links.

Other things you can ask:

- "Here's my renewal email. Update the due date and amount on my card."
- "Make one wallet card for my car, health and travel policies."
- "Use this photo of my policy page."

To try it without a real policy, use [examples/sample-policy.md](examples/sample-policy.md).

![Four insurance cards in a row](docs/images/cards.png)

## Supported policies

![Fourteen policy types, each with its own picture](docs/images/types.png)

| Type | Useful extra on the card | Shortcut |
|---|---|---|
| Health | Room limit or cover end | Network hospitals |
| Group health | Member number | Network hospitals |
| Critical illness | Sum insured | Claims |
| Personal accident | Medical limit | Network hospitals |
| Life | Sum insured | Claims |
| Savings and annuity | Maturity date | Policy services |
| Car | Plate number | Garages and roadside help |
| Compulsory motor (Por Ror Bor) | Plate number | Claims |
| Motorbike | Plate number | Garages |
| Travel | Destination or cover end | 24-hour assistance |
| Home and contents | Property nickname | Report damage |
| Pet | Pet's name | Vets |
| Device | Model | Repair center |
| Anything else | You choose | Claims |

## Supported insurers

Any insurer works. These already have checked contacts, so setup is quicker:

| Insurer | Country | Last checked |
|---|---|---|
| FWD Life Insurance | Thailand | 17 December 2026 |
| Roojai | Thailand | 17 December 2026 |
| AXA Insurance | Thailand | 17 December 2026 |

For others, Claude searches the insurer's official site and asks you to confirm what it finds. [Add an insurer](CONTRIBUTING.md) to help the next person.

## How links are checked

- Links and numbers come from the insurer's official website first.
- Links inside an email aren't trusted, because emails can be faked. They're used only if they match the official site.
- Each one is marked **Verified**, **Found elsewhere**, **Couldn't check** or **Not found**.
- You open them and confirm before anything is built.

Contacts change. Always check the emergency number against your own policy.

## Privacy

- **What you share goes to Claude.** A PDF, email or photo you add to the chat is sent to Anthropic to be read, under the terms and settings of your Claude account. It isn't processed only on your device.
- Cover your ID number, address and medical details first, or type the fields instead.
- The skill tells Claude not to store ID, passport, bank or card numbers, beneficiaries or medical details.
- The widget is private to your Claude account and can't be shared. This project has no server and collects nothing.
- Never post a real policy in an issue or pull request.

## Limits

- Website and LINE open directly. Call and Email show the number or address, because Claude widgets can't open the dialer or mail app.
- Claude widgets don't run on Apple Watch.
- "Mark as paid" changes only the card. It doesn't pay your insurer.
- The glass look is painted inside the card. It doesn't blur your wallpaper.

## What tapping shows

![The widget, and contact screens for FWD, Roojai and AXA](docs/images/tap.png)

## What's in this repository

```text
.claude-plugin/marketplace.json     Lets Claude install from this repository
plugins/insurance-card-widget/      The plugin
  skills/insurance-card-widget/
    SKILL.md                        The steps Claude follows
    references/insurers.md          Checked contacts for each insurer
    references/policy-types.md      What each policy type shows
    references/design.md            The glass design
dist/                               The skill as one file to upload
docs/                               Images, GIF and video
examples/                           A made-up policy to try
```

## Logos and trademarks

This is an independent project. It isn't affiliated with, sponsored by or endorsed by any insurer or Anthropic. Insurer names are used only to say whose policy a card describes. Logos aren't included, because they belong to their owners. All artwork here is original.

A card isn't an official insurance card or proof of cover. Your policy document always decides what's covered.

## License

[MIT](LICENSE)
