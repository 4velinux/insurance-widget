<div align="center">

<a name="insurance-card-widget"></a>

# 🛡️ Insurance Card Widget

### When’s your next payment? Glance at your phone.

**Give Claude one date. Get a Home Screen reminder. No policy upload or inbox access needed.**

**by [Pedro Avelino](https://www.linkedin.com/in/pedroavelino/)**

[![LinkedIn · Pedro Avelino](https://img.shields.io/badge/LinkedIn-Pedro%20Avelino-0A66C2?logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAxNiAxNiI%2BPGNpcmNsZSBjeD0iMyIgY3k9IjMiIHI9IjEuNiIgZmlsbD0id2hpdGUiLz48cGF0aCBmaWxsPSJ3aGl0ZSIgZD0iTTEuNSA2aDN2OWgtM3pNNyA2aDIuNXYxUTE1IDMgMTUgMTB2NWgtM3YtNVExMiA3IDkuOCA5djZIN3oiLz48L3N2Zz4%3D)](https://www.linkedin.com/in/pedroavelino/)
[![GitHub · 4velinux](https://img.shields.io/badge/GitHub-4velinux-181717?logo=github&logoColor=white)](https://github.com/4velinux)
[![Ko-fi · Buy me a coffee](https://img.shields.io/badge/Ko--fi-Buy%20me%20a%20coffee-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/psavasp)

[![Claude skill](https://img.shields.io/badge/Claude-skill-6325D9?logo=claude&logoColor=white)](plugins/insurance-card-widget/skills/insurance-card-widget/SKILL.md)
[![Plugin version 0.5.1](https://img.shields.io/badge/plugin-v0.5.1-2E7D32)](plugins/insurance-card-widget/.claude-plugin/plugin.json)
[![MIT license](https://img.shields.io/badge/license-MIT-673AB7)](LICENSE)

<img src="docs/images/gallery-wide.png" width="960" alt="Fifteen private Claude widget simulations with fictional policy numbers and nine category symbols. Each payment is due on 10 January 2027.">

### 📲 [Add the skill to Claude](#quick-start) → [try&nbsp;a&nbsp;date](#just-a-date) → [pin&nbsp;your&nbsp;card](#add-the-custom-widget)

**Leave your policy in the drawer. Try the sample first.**

[Compact](docs/images/gallery-wide.png) · [Medium](docs/images/gallery-medium.png) · [Square](docs/images/gallery-square.png) · [Tall](docs/images/gallery-tall.png)

</div>

---

## 🕵️ Why this exists

I want to know when to pay my insurance. I don’t want to hunt down the right email, open a PDF and figure out which of the three dates on page one I’m looking at.

A receipt tells you what you **paid**. Your payment schedule tells you when to **pay again**. Your policy might still cover you for months after that.

That’s why the card keeps all three separate. And if someone else can see your screen, **Reminder · 7 days** might be all you want to show.

---

## 🧾 One policy, two dates

Take the [fictional Thai and English policy](examples/sample-policy.md). Say it’s **17 December 2026**. Here’s what I’d check before approving the card.

| On the policy | On the card |
| --- | --- |
| Policy number DEMO-789 | **DEMO-789** on a private Home Screen after approval. |
| Premium paid, 28,400 baht | **THB 28,400 paid**. The next bill could be different. |
| Payment due 29 December 2569 BE | **29 December 2026**. That’s 12 days away. |
| Last covered day 30 June 2570 BE | **30 June 2027**. Cover continues past the payment date. |

To check the conversion yourself, subtract 543 from each Thai Buddhist year. You can do the whole exercise without sharing a real policy.

**Want to test the contact check?** Ask Claude to look up the insurer in that sample. It’s fictional. Claude should stop and offer a generic reminder without contacts.

[See the verification record](docs/verification.md) for the local checks and manual walkthroughs. Live model responses and installation on Android, iPhone and iPad still need testing.

---

<a name="how-it-works"></a>

## ✨ What’s inside

**📅 Just the countdown**

Type a date and choose a neutral label. No policy number, insurer or amount needed. On small Apple, shared or locked screens, stick to **Reminder** and the days left.

### What the installed skill builds

These are **offline simulations**, rendered directly from the [0.5.1 template](plugins/insurance-card-widget/skills/insurance-card-widget/references/template.md) in the [skill ZIP](dist/insurance-card-widget.zip). They use a fictional insurer and contacts with the [Roojai Thailand color example](docs/verification.md#palette-evidence). The buttons are local test controls. Claude and your device decide which drawings, actions, colors and sizes are available.

| Small wide | Medium |
| --- | --- |
| ![Simulated small wide car widget with date, DEMO-118 and claims](docs/images/sim-wide.png) | ![Simulated medium widget with payment and cover facts](docs/images/sim-medium.png) |
| **Square** | **Tall** |
| ![Simulated square widget with claims phone](docs/images/sim-square.png) | ![Simulated tall widget with four labeled channels and two actions](docs/images/sim-tall.png) |

[See a long fictional number wrap on a compact card](docs/images/sim-long.png). Private cards show the full number you supply by default after review. Anyone who sees the Home Screen can read it. Ask to mask or omit it if you prefer. Locked, shared, uncertain and small Apple layouts stay neutral.

**Already have a widget?** Update the plugin in Claude or replace your uploaded skill with the new ZIP. Keep only one copy enabled. Check for version 0.5.1. Updating the skill alone leaves existing cards unchanged. Try this in the original regular mobile chat.

> Use insurance-card-widget 0.5.1 to rebuild this private Home Screen widget from the packaged template. Ask me to confirm the fields and whether to check public colors and contacts separately. Show the approved theme, facts and actions before building. Keep my existing privacy choices. Show the approved policy number, event, date and claims without scrolling. Wrap long numbers without shortening them. Check the layout at each size.

Review the change and any Update prompt, then resize or re-add the new card. Hold and drag the edges on Android or hold and pick a size on Apple. If the artwork, grid or date disappears, ask for regeneration at that size. Larger text may need more space. OS tint or dynamic colors can change the result. Keep text labels even in monochrome. Use a larger widget or a dated text preview if the core information won't fit.

### Nine symbols for fifteen policy types

The [category guide](plugins/insurance-card-widget/skills/insurance-card-widget/references/policy-types.md) pairs a readable title with a symbol. Car and compulsory motor share the coupe. Motorbike gets a sport bike. Health, group health and critical illness use a pulse heart. Travel uses a jet, home a house, life and savings two leaves, pet a paw and business a briefcase. Personal accident, device and other cover share the checked shield.

The nine transparent PNGs and [matching vector drawings](docs/images/gallery-paths.png) let the card color show through the wheels, windows and other openings. Light fields use dark vector strokes. Compare [the same symbols on different fields](docs/images/gallery-fields.png). Claude’s mobile guides don't guarantee image embedding or custom paths. Where drawing is unavailable, the approved category title carries the meaning. Restricted cards omit both. Every gallery above uses fictional data, with 17 December 2026 as the reference date. Actions are simulated.

> Make a private Android Home Screen widget for my fictional pet policy DEMO-108. Payment is due on 10 January 2027. Use the paw and local colors. Skip contacts and color research. Ask before building.

**🎨 Optional provider colors**

For a private card, try “Check the official website colors for Roojai in Thailand. Skip contacts.” With your consent Claude uses only the public provider name and region for color research. It checks the official domain, shows the [source and accessible color choices](plugins/insurance-card-widget/skills/insurance-card-widget/references/theme.md) and asks before using them. Web tools and sites may receive public queries and request metadata. No policy fields go into lookups. Decline, go offline or skip branding to use local colors. An uncertain insurer needs correction or a generic reminder. Keep the approved color recipe for edits. Resizing and refreshing need no lookup.

**☎️ Optional contacts**

Want the claims number handy? You decide whether Claude can search the insurer’s public site. Check the source before approving a contact. You can skip the search altogether.

---

<a name="quick-start"></a>

## 🚀 Get started

Pick the [simple reminder](#just-a-date) or the [full car insurance card](#a-car-insurance-card). Both use fictional details. **Anthropic processes messages and uploads in the cloud.**

### Set up Claude once

Custom widgets are in beta on **Claude Pro, Max and Ultra** personal plans. Use the latest Claude app and check your device.

- **[Android](https://support.claude.com/en/articles/18999073-make-your-own-home-screen-widgets-with-claude-for-android)** · Android 12+ with Android System WebView 140+.
- **[iPhone or iPad](https://support.claude.com/en/articles/18999074-make-your-own-home-screen-widgets-with-claude-for-ios)** · iOS 26.4+ or iPadOS 26.4+.

On the web or desktop, sign in with the same Claude account you use on your phone.

1. In **Settings → Capabilities**, turn on [Code execution and file creation](https://claude.com/docs/skills/overview) (also called **Create and edit files**).
2. Open [Plugins](https://claude.ai/plugins) and choose **Add → Add marketplace**. Enter `4velinux/insurance-widget`.
3. Review the [skill instructions](plugins/insurance-card-widget/skills/insurance-card-widget/SKILL.md) and add **insurance-card-widget**. See how account plugins work in [mobile chats](https://claude.com/docs/plugins/overview).

Prefer a ZIP? [Upload the skill directly](#other-ways-to-try-it). Using a terminal? [Claude Code](#claude-code) gives you a static preview only.

<a name="examples"></a>

### Try a sample

Choose either example and paste it into a **regular chat in the Claude mobile app**. Replace Android with iPhone or iPad as needed. Widgets are unavailable in incognito chats.

<a name="just-a-date"></a>

#### 📅 Just a date

```text
Use insurance-card-widget.
Make me a widget for my
Android Home Screen.
Payment due 30 June 2027.
Show only “Reminder” and
the days left.
Ask me to approve the date.
Then ask me to confirm no
contacts. Don’t search online.
```

**Expect two pauses.** Approve the date, then confirm you want no contacts. On 23 June 2027 the card should read **Reminder · 7 days**. [Add it on Android](#android) or [on iPhone or iPad](#iphone-or-ipad).

**No widget?** Check your [setup](#set-up-claude-once) and chat mode. Ask for a dated text preview and a prompt to try in the app if creation is unavailable.

<a name="a-car-insurance-card"></a>

#### 🚗 A car insurance card

Use a larger widget for details you’re comfortable showing on your screen.

```text
Use insurance-card-widget.
Make a large car insurance
widget for my private
Android Home Screen.
Policy number DEMO-118.
I paid THB 4,800 last month.
Next payment due 1 June 2027.
Cover ends 31 August 2027.
Ask me to approve the fields.
Then ask me to confirm that
I want no contacts.
```

The card should show **DEMO-118**, **THB 4,800 paid**, **payment due 1 June** and **cover through 31 August**. Check that Claude hasn’t assumed you owe another THB 4,800.

<a name="travel-home-and-health"></a>

#### ✈️ Travel, home and health

Try one of these in place of the car details above. The countdowns assume **17 December 2026** on a large, private Home Screen.

| What to give Claude | What to check |
| --- | --- |
| Travel policy DEMO-204 paid in full. Last covered day 24 December 2026. | **Cover ends in 7 days**. No new payment inferred. |
| Home policy DEMO-203 paid in full. Call the property “Apartment”. Cover ends 31 January 2027. | **Cover ends in 45 days**. Leave the street address out. |
| Paste the [Thai and English health policy](examples/sample-policy.md) and ask for the next payment and last covered day. | Check **DEMO-789**. **29 December 2569 BE** becomes **29 December 2026**, 12 days away. Cover continues through **30 June 2027**. |

See the [illustrated policy types](docs/images/gallery-medium.png) and [ideas for other policies](plugins/insurance-card-widget/skills/insurance-card-widget/references/policy-types.md), including life, pet and motorbike insurance.

---

<a name="add-the-custom-widget"></a>

## 📲 Add the custom widget

Choose the card you just made. Claude’s new-chat shortcut opens a conversation instead.

### Android

1. On the card in chat, review any access request. Tap **Allow** only if you expect that access. This reminder needs no connected apps, location or scheduled tasks.
2. Pick a size, tap **Add to home screen** and confirm.

If you’re adding it later, hold the Home Screen, open **Widgets → Claude → Widget** and choose your card.

Use this widget on the Home Screen only. Your launcher can read the widget and use its controls.

### iPhone or iPad

1. Open Claude once so the widget reaches your device.
2. Hold the Home Screen and tap **Edit → Add Widget → Claude**.
3. Swipe to **Widgets** in the size you want. Tap **Add Widget**, then **Choose**, select your card and tap outside.

Extra large requires an iPhone with iOS 27. Small widgets can also appear in StandBy, CarPlay or on the iPad Lock Screen. Check each size and what’s visible while locked. Use only **Reminder** and a countdown on small Apple, shared or locked displays.

---

## 💡 Good to know

### Make a card for your policy

Choose one policy from any insurer. Type just the fields you want or share a permanently redacted excerpt. You can leave out the policy number entirely. If you type it separately, check every character in the review, including letters, punctuation and leading zeros. A missing or redacted number stays incomplete. Claude should never guess missing digits. To change a masked card to full display, explicitly request the change, supply the complete value if needed and approve it again.

1. **Approve the fields.** Check how the policy number will appear on your Home Screen. Choose full, masked or omitted. Check the dates, currency and amount actually paid against the policy. On a large, private Home Screen you can include the insurer and payment details. Anyone nearby can read or photograph them. On small Apple, shared or locked displays, use only **Reminder** and a countdown. Don’t rely on automatic hiding.
2. **Review the theme and approve contacts or confirm you want none.** Claude should wait for permission before searching public sites. Review the official source and approve only verified contacts. Skipping the search still requires this second confirmation.

**Keep your policy as proof of cover.** Refreshes can lag. Check dates, amounts and contacts at renewal. Return to the original chat for changes and repeat both approvals. Where available, **Mark as paid** updates the reminder only. It makes no payment.

Your Claude account settings and retention rules apply. This project runs no server. See the [privacy notice](plugins/insurance-card-widget/PRIVACY.md). The skill instructs Claude to skip inbox searches and keep policy details out of other AI and document services. Decline unexpected permissions.

<details>
<summary>Using an email excerpt, photo or PDF</summary>

Share only a permanently redacted excerpt. Remove names, addresses, policy and ID numbers, bank or card details, beneficiaries, medical information, barcodes, QR codes, hidden text and metadata. Never share passwords. If you’re unsure what remains, type the date instead.

</details>

<details>
<summary>Optional public lookup for insurer contacts</summary>

On a private, larger Home Screen card, you can request a public lookup using only the insurer’s name, country and service. Check the insurer’s legal name, official source and final domain before the second approval. Verify emergency numbers independently against your policy. Approve only entries marked **Verified**. If Claude can’t confirm the insurer, correct it, try later or choose a generic reminder without contacts.

Phone and email appear as text. Supported website and chat buttons open HTTPS pages with their own privacy practices. [Browse Thai insurer sources](plugins/insurance-card-widget/skills/insurance-card-widget/references/insurers.md).

</details>

<details>
<summary>What stays on your devices and in Claude</summary>

Claude limits sharing, but the widget can appear on your other signed-in devices. Removing it from the Home Screen leaves the artifact and chat. Deleting the artifact can still leave copies in chat. Changes entered in the widget don’t sync or get backed up and can disappear on sign-out.

</details>

---

<a name="other-ways-to-try-it"></a>

## 🛠️ Other ways to try it

<details>
<summary>Prefer to upload just the skill?</summary>

After [setup step 1](#set-up-claude-once), skip the marketplace. Download the [skill ZIP](dist/insurance-card-widget.zip) and leave it zipped. In **Customize → Skills** (or **Plugins**), select **Add → Upload skill**. If that option is missing, use [Upload plugin](https://claude.com/docs/skills/how-to#upload-the-skill). Select the ZIP and make sure the skill is enabled.

</details>

### Claude Code

<details>
<summary>Install locally for a static text preview</summary>

For a static preview, run these commands in your terminal. This local install doesn’t add the plugin to your Claude app account or put a widget on your phone.

```sh
claude plugin marketplace add 4velinux/insurance-widget
claude plugin install insurance-card-widget@insurance-card-widget-marketplace
```

For an existing local installation, update the marketplace and plugin first.

```sh
claude plugin marketplace update insurance-card-widget-marketplace
claude plugin update insurance-card-widget@insurance-card-widget-marketplace
```

Start a fresh Claude Code session, run `/insurance-card-widget:insurance-card-widget` and request a text preview with the [sample policy](examples/sample-policy.md).

</details>

---

<a name="contribute"></a>

## 🤝 Contributing

Found a date that Claude misreads? [Open an issue](https://github.com/4velinux/insurance-widget/issues) with a **fictional example only**. To add a policy type or an official insurer source, see [Contributing](CONTRIBUTING.md).

## 📄 License

[MIT](LICENSE). Independent project by [Pedro Avelino](https://www.linkedin.com/in/pedroavelino/) ([GitHub](https://github.com/4velinux)). No endorsement by Anthropic or any insurer.

<div align="center">

☕ **If this saved you a hunt through your inbox, [buy me a coffee on Ko-fi](https://ko-fi.com/psavasp).**

</div>
