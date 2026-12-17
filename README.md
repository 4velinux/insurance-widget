<div align="center">

<a name="insurance-card-widget"></a>

# 🛡️ Insurance Card Widget

### Which number do I call, and what’s my policy number?

Your car breaks down miles from home. The roadside assistance line and your policy number are buried in an email from six months ago.

**Before you go, ask Claude to put both numbers on one large, private Home Screen card.** Check the roadside line against your policy. When you need help, call the number on the card and read your policy number to the operator.

### 📲 [Set up Claude](#quick-start) → [Make a car card](#a-car-insurance-card) → [Pin your card](#add-the-custom-widget)

[Only have your phone?](#phone-only) · [Try a demo without the plugin](#mobile-demo)

[45s silent film](docs/demo.mp4) · [18s GIF](docs/images/demo.gif) · [See the cards](#how-it-works)

**by [Pedro Avelino](https://www.linkedin.com/in/pedroavelino/)**

[![LinkedIn · Pedro Avelino](https://img.shields.io/badge/LinkedIn-Pedro%20Avelino-0A66C2?logo=data:image/svg%2bxml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAxNiAxNiI%2BPGNpcmNsZSBjeD0iMyIgY3k9IjMiIHI9IjEuNiIgZmlsbD0id2hpdGUiLz48cGF0aCBmaWxsPSJ3aGl0ZSIgZD0iTTEuNSA2aDN2OWgtM3pNNyA2aDIuNXYxUTE1IDMgMTUgMTB2NWgtM3YtNVExMiA3IDkuOCA5djZIN3oiLz48L3N2Zz4%3D)](https://www.linkedin.com/in/pedroavelino/)
[![GitHub · 4velinux](https://img.shields.io/badge/GitHub-4velinux-181717?logo=github&logoColor=white)](https://github.com/4velinux)
[![Ko-fi · Buy me a coffee](https://img.shields.io/badge/Ko--fi-Buy%20me%20a%20coffee-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/psavasp)

[![Claude skill](https://img.shields.io/badge/Claude-skill-6325D9?logo=claude&logoColor=white)](plugins/insurance-card-widget/skills/insurance-card-widget/SKILL.md)
[![Plugin version 0.6.0](https://img.shields.io/badge/plugin-v0.6.0-2E7D32)](plugins/insurance-card-widget/.claude-plugin/plugin.json)
[![MIT license](https://img.shields.io/badge/license-MIT-673AB7)](LICENSE)

</div>

---

<a name="examples"></a>
<a name="a-car-insurance-card"></a>

## 🚗 A car insurance card

> **Demo Mutual** · Fictional example only · Do not call<br>
> **Roadside help** · (202) 555-0148<br>
> **Policy** · AUTO-007418<br>
> **Cover ends** · 31 August 2027

For your own policy, choose a **large, private Home Screen card**. When there’s room, the verified roadside number stays visible alongside **Call** and your policy number. If your device doesn’t support a dialer button, use the number shown as text. Smaller layouts may not show both numbers.

### Add your own roadside number

Open your policy email at home and find the breakdown number for the region where you’ll be driving. **Anthropic processes messages and uploads in the cloud.** Type only the fields you want to share. Claude doesn’t need access to your inbox.

Anyone who sees your Home Screen can read the card. For small Apple widgets, shared screens or anything visible while locked, choose [just a date](#just-a-date).

[Set up Claude](#quick-start), fill in the brackets and paste this into a **regular chat in the Claude mobile app**. Widgets are unavailable in incognito chats. Prefer to [practice with fictional details](#try-it-with-fictional-details) first?

```text
Use insurance-card-widget.
Make a large car insurance
widget for my private
[device] Home Screen.
Show my policy number [number]
and roadside line together.
Cover through [date].
My insurer is [legal name]
in [country]. Use local colors.
Review my details and lookup
permissions together.
I allow a public contact check
for roadside assistance only.
Compare [phone from my policy]
with the official listing.
Keep my details out of searches.
Show me the source with my card.
```

1. **Review once.** Check your dates and every character of your policy number, including leading zeros. Private cards show the full number by default. You can ask to show only the last three characters (•••418) or leave the number off. Approve the fields and your lookup choices together.
2. **Check the line.** Compare Claude’s source with your policy. Check the country, hours and service. The claims team may use a different number. An email alone doesn’t verify a line. Claude should leave out any line it can’t confirm.
3. **Check your phone.** [Pin the card](#add-the-custom-widget) and check that you can read both numbers together. Enlarge it if needed. Keep your policy handy as proof of cover and a backup for the phone number.

### 💬 Which buttons appear?

By default, a private card with room for actions leads with **one verified official messenger** for your insurer, region and product. Look for a speech bubble and the channel’s name, such as LINE, WhatsApp or Web chat. A phone number alone never establishes a WhatsApp account. Without a verified messenger, Claude uses a verified **Contact** page or tells you messaging is unavailable.

Claude chooses the other labels and icons to fit your policy. You might see a handset for **Call**, a document for **Claims**, a wrench for **Roadside** or a hospital for **Hospitals**. If assistance and roadside help share a number, Claude uses one call action. Ask for a preferred channel or say “no contacts” to skip them all.

External actions require your tap and any device permissions. **Call** can open a supported dialer. You still place the call. The widget never sends a message, fills in personal details or files a claim. Unsupported actions fall back to text. Extra details can appear on an expanded private card or in chat.

### Try it with fictional details

Want to practice without sharing your policy? Paste this in a regular Claude mobile chat. Substitute iPhone or iPad for Android as needed.

```text
Use insurance-card-widget.
Make a large car insurance
widget for my private
Android Home Screen.
Use fictional Demo Mutual.
Policy number AUTO-007418.
Cover through 31 August 2027.
Show the full policy number.
Use local colors. No contacts
or searches. Review my fields
with me before building.
```

Expect **Policy · AUTO-007418** and **Cover ends · 31 August 2027**. The skill leaves out the fictional phone line. For a text-only illustration of both numbers, try the [standalone demo](#mobile-demo).

---

<a name="quick-start"></a>

## 🚀 Get started

### Set up Claude once

Custom widgets are in beta on **Claude Pro, Max and Ultra** personal plans. Use the latest Claude app and check your device.

- **[Android](https://support.claude.com/en/articles/18999073-make-your-own-home-screen-widgets-with-claude-for-android)** · Android 12+ with Android System WebView 140+.
- **[iPhone or iPad](https://support.claude.com/en/articles/18999074-make-your-own-home-screen-widgets-with-claude-for-ios)** · iOS 26.4+ or iPadOS 26.4+.

### Install on the web or desktop

Claude’s [plugin guide](https://claude.com/docs/plugins/overview) documents installation on claude.ai or in Claude Desktop. The [platform guide](https://claude.com/docs/plugins/platform-support) covers using those skills in mobile chats. Neither guide documents installing a plugin inside the Android or iPhone app.

1. In **Settings → Capabilities**, turn on [Code execution and file creation](https://claude.com/docs/skills/overview) (also called **Create and edit files**).
2. Open [Customize → Plugins](https://claude.ai/customize/plugins) and choose **Add → Add marketplace**. Enter `4velinux/insurance-widget`.
3. Select **Insurance Card Widget** (`insurance-card-widget`), review the [skill instructions](plugins/insurance-card-widget/skills/insurance-card-widget/SKILL.md) and choose **Add**. Make sure it’s enabled.
4. Open Claude on Android or iPhone with the **same account and organization**. Start a regular chat and [make your car card](#a-car-insurance-card), [use another policy](#travel-home-and-health) or [start with just a date](#just-a-date).

Prefer a ZIP? [Upload the skill directly](#other-ways-to-try-it). Using a terminal? [Claude Code](#claude-code) gives you a static preview only.

<a name="phone-only"></a>

### 📱 Only have your phone?

**Unverified browser workaround.** Open [claude.ai/plugins](https://claude.ai/plugins) in Chrome or Safari. Sign in with the account and organization you use in the app. If needed, request the desktop site from the browser menu.

If the controls appear, follow the [setup steps above](#install-on-the-web-or-desktop). Use **Add → Add marketplace**, enter `4velinux/insurance-widget`, then add and enable **Insurance Card Widget**. Return to the Claude app for the chat. If you can’t find those controls, try the demo below or finish setup on a computer.

<a name="mobile-demo"></a>

### 🚗 Try a widget without the plugin

Paste this into a **regular chat in the Claude mobile app**. No upload required. This uses Claude’s own widget feature. It doesn’t install the plugin or guarantee the plugin’s template or privacy checks.

```text
Make a large Home Screen widget
for a fictional car policy.
Label it “Demo Mutual”.
Show “Demo only. Do not call.”
Group these three lines.
Roadside help (202) 555-0148
Policy AUTO-007418
Cover ends 31 August 2027
Plain text. No dialer, links,
searches or connected apps.
Ask who can see my screen.
Show me the fields and wait for
my approval before building.
```

Keep the demo details fictional. Before [pinning the card](#add-the-custom-widget), check what others could read at each size and while locked. For a real policy, [verify the roadside number](#add-your-own-roadside-number) first.

**No widget?** Check your setup and chat mode. If creation is unavailable, ask for a dated text preview and a prompt to try in the app.

---

<a name="add-the-custom-widget"></a>

## 📲 Add the custom widget

Choose the card you just made. Claude’s new-chat shortcut opens a conversation instead.

### Android

1. On the card in chat, review any access request. Tap **Allow** only if you expect that access. This card needs no connected apps, location or scheduled tasks.
2. Pick a size, tap **Add to home screen** and confirm.

If you’re adding it later, hold the Home Screen, open **Widgets → Claude → Widget** and choose your card.

Use this widget on the Home Screen only. Your launcher can read the widget and use its controls.

### iPhone or iPad

1. Open Claude once so the widget reaches your device.
2. Hold the Home Screen and tap **Edit → Add Widget → Claude**.
3. Swipe to **Widgets** in the size you want. Tap **Add Widget**, then **Choose**, select your card and tap outside.

Extra large requires an iPhone with iOS 27. Small widgets can also appear in StandBy, CarPlay or on the iPad Lock Screen. Check each size and what’s visible while locked. Use only **Reminder** and a countdown on small Apple, shared or locked displays. If you’re unsure where the card can appear, keep all sizes neutral.

---

## 🛡️ Other ways to use the card

<a name="travel-home-and-health"></a>

### ✈️ Travel, home and health

Start a separate card for each policy. For travel, you might want the assistance line abroad. For home, you might want the emergency repair line. Use the same contact checks as for the car, or skip contacts as in these examples. The countdowns assume **17 December 2026** on a large, private Home Screen.

| What to give Claude | What to check |
| --- | --- |
| Travel policy DEMO-204 paid in full. Last covered day 24 December 2026. | **Cover ends in 7 days**. No new payment inferred. |
| Home policy DEMO-203 paid in full. Call the property “Apartment”. Cover ends 31 January 2027. | **Cover ends in 45 days**. Leave the street address out. |
| Paste the [Thai and English health policy](examples/sample-policy.md) and ask for the next payment and last covered day. | Check **DEMO-789**. **29 December 2569 BE** becomes **29 December 2026**, 12 days away. Cover continues through **30 June 2027**. |

See the [illustrated policy types](docs/images/gallery-medium.png) and [ideas for other policies](plugins/insurance-card-widget/skills/insurance-card-widget/references/policy-types.md), including life, pet and motorbike insurance.

<a name="just-a-date"></a>

### 📅 Just a date

```text
Use insurance-card-widget.
Make me a widget for my
Android Home Screen.
Payment due 30 June 2027.
Show only “Reminder” and
the days left.
Confirm the date with me.
No contacts or web searches.
```

Approve the date in the review. On 23 June 2027 the card should read **Reminder · 7 days**. [Add it on Android](#android) or [on iPhone or iPad](#iphone-or-ipad).

### 🧾 One policy, two dates

Take the [fictional Thai and English policy](examples/sample-policy.md). Say it’s **17 December 2026**. Here’s what I’d check before approving the card.

| On the policy | On the card |
| --- | --- |
| Policy number DEMO-789 | **DEMO-789** on a private Home Screen after approval. |
| Premium paid, 28,400 baht | **THB 28,400 paid**. The next bill could be different. |
| Payment due 29 December 2569 BE | **29 December 2026**. That’s 12 days away. |
| Last covered day 30 June 2570 BE | **30 June 2027**. Cover continues past the payment date. |

To check the conversion yourself, subtract 543 from each Thai Buddhist year. You can do the whole exercise without sharing a real policy.

Try a contact lookup with that sample. The insurer is fictional, so Claude should omit branding and contacts and keep only approved neutral information. See the [verification record](docs/verification.md) for local tests and walkthroughs.

---

<a name="how-it-works"></a>

## ✨ What’s inside

### 🎬 See the card in use

These [illustrations](scripts/demo/SOURCES.md) and offline simulations show full fictional policy numbers. You can ask Claude to mask or omit yours. The buttons are examples. The layout, colors and actions can vary with your device, available space and verified services.

<div align="center">

<a href="docs/demo.mp4"><img src="docs/images/hero.png" width="960" alt="Illustrated insurance widget demo. Open the silent film."></a>

[45s silent film](docs/demo.mp4) · [18s GIF](docs/images/demo.gif) · [Still](docs/images/hero.png) · [Poster](docs/images/demo-poster.jpg)

</div>

### 🪪 Expanded cards

On a private expanded view, look for the approved policy details and additional help that didn’t fit on the smaller card. If your app doesn’t offer this view, check Claude’s reply.

<p align="center">
  <a href="docs/images/card-car.png"><img src="docs/images/card-car.png" width="295" alt="Simulated expanded car insurance card"></a>
  <a href="docs/images/card-health.png"><img src="docs/images/card-health.png" width="295" alt="Simulated expanded health insurance card"></a>
  <a href="docs/images/card-travel.png"><img src="docs/images/card-travel.png" width="295" alt="Simulated expanded travel insurance card"></a>
</p>

### 📱 Large Home Screen widgets

<p align="center">
  <a href="docs/images/widget-car.png"><img src="docs/images/widget-car.png" width="400" alt="Simulated large car insurance widget"></a>
  <a href="docs/images/widget-health.png"><img src="docs/images/widget-health.png" width="400" alt="Simulated large health insurance widget"></a>
  <a href="docs/images/widget-travel.png"><img src="docs/images/widget-travel.png" width="400" alt="Simulated large travel insurance widget"></a>
  <a href="docs/images/widget-home.png"><img src="docs/images/widget-home.png" width="400" alt="Simulated large home insurance widget"></a>
</p>

### ↔️ What changes when you resize?

Hold the widget and drag its edges on Android. On iPhone or iPad, hold it and choose a size. The [0.6.0 template](plugins/insurance-card-widget/skills/insurance-card-widget/references/template.md) reflows facts and actions to fit. The approved policy number should [wrap without losing digits](docs/images/sim-long.png) on private layouts. A smaller size can drop secondary actions or move details into chat. Check the assistance number after resizing.

| Small wide | Medium |
| --- | --- |
| ![Simulated compact car insurance widget](docs/images/sim-wide.png) | ![Simulated medium car insurance widget](docs/images/sim-medium.png) |
| **Square** | **Tall** |
| ![Simulated square car insurance widget](docs/images/sim-square.png) | ![Simulated tall car insurance widget](docs/images/sim-tall.png) |

### 🔄 Already have a widget?

Update the plugin in Claude or replace your uploaded skill with the [latest ZIP](dist/insurance-card-widget.zip). Keep one copy enabled. If you installed an earlier build labeled 0.6.0, an update may keep the cached copy. Refresh the marketplace and reinstall the plugin, or replace the standalone ZIP.

**Updating the skill leaves existing widgets unchanged.** In the original regular mobile chat, try this.

> Rebuild this Home Screen widget using the insurance-card-widget 0.6.0 template. Keep my privacy choices, contact preferences and approved colors. Keep the policy display and date readable without scrolling. Show verified assistance digits beside Call where space allows. Check each size and tell me what didn’t fit.

Review changed private details or visibility and any new permissions. Unchanged approved fields don’t need another review. Check any **Update** prompt and re-add the card if needed. Larger text can take more room and system tint can change the colors. If text clips, ask Claude to regenerate at that size, enlarge the widget or request a dated text preview.

### Nine symbols for fifteen policy types

<div align="center">

<img src="docs/images/gallery-wide.png" width="960" alt="Fifteen simulated private widgets with fictional policies and nine category symbols.">

[Compact](docs/images/gallery-wide.png) · [Medium](docs/images/gallery-medium.png) · [Square](docs/images/gallery-square.png) · [Tall](docs/images/gallery-tall.png)

</div>

The [category guide](plugins/insurance-card-widget/skills/insurance-card-widget/references/policy-types.md) pairs a readable title with a symbol. Car and compulsory motor share the coupe. Motorbike gets a sport bike. Health, group health and critical illness use a pulse heart. Travel uses a jet, home a house, life and savings two leaves, pet a paw and business a briefcase. Personal accident, device and other cover share the checked shield.

The nine transparent PNGs and [matching vector drawings](docs/images/gallery-paths.png) let the card color show through the wheels, windows and other openings. Light fields use dark vector strokes. Compare [the same symbols on different fields](docs/images/gallery-fields.png). Claude’s mobile guides don't guarantee image embedding or custom paths. Where drawing is unavailable, the approved category title carries the meaning. Restricted cards omit both. See the [policy examples](docs/images/types.png) and [sample controls](docs/images/tap.png).

> Make a private Android Home Screen widget for my fictional pet policy DEMO-108. Payment is due on 10 January 2027. Use the paw and local colors. Skip contacts and color research. Ask before building.

**🎨 Optional provider colors**

For colors alone, try “Check the official website colors for Roojai in Thailand. Skip contacts.” Claude uses only the public provider and region for this lookup. Color permission never authorizes a contact lookup or adds buttons. Claude reports the [source and color choices](plugins/insurance-card-widget/skills/insurance-card-widget/references/theme.md) or explains why it used local colors. See the [palette example](docs/verification.md#palette-evidence). Keep the color recipe for edits. Resizing and refreshing need no new search.

---

## 💡 Good to know

### Make a card for your policy

Choose one policy from any insurer. Type just the fields you want or share a permanently redacted excerpt. You can leave out the policy number entirely. If you type it separately, check every character in the review, including letters, punctuation and leading zeros. Claude should omit incomplete numbers and never guess missing digits. Masking and omission carry over when you resize or rebuild. To change a masked card to full display, explicitly request the change, supply the complete value if needed and approve it again.

**One review, two optional permissions.** Check the dates, amount actually paid, visibility and policy number together. Public contact checks and official color research are separate choices, both off by default. Claude can use local colors and current, independently verified public service details you supply without a web search. You can skip all contacts. Claude chooses the actions and reports its sources and omissions with the result. Your device may still ask for access or confirmation.

**Keep your policy as proof of cover.** This AI-generated reminder can contain mistakes. Refreshes can lag. Check dates, amounts and contacts at renewal and use the original chat for changes. Where available, **Mark as paid** updates the reminder only. It makes no payment.

Your Claude account settings and retention rules apply. This project runs no server. See the [privacy notice](plugins/insurance-card-widget/PRIVACY.md). The skill instructs Claude to skip inbox searches and keep policy details out of other AI and document services. Decline unexpected permissions.

<details>
<summary>Using an email excerpt, photo or PDF</summary>

Share only a permanently redacted excerpt. Remove names, addresses, policy and ID numbers, bank or card details, beneficiaries, medical information, barcodes, QR codes, hidden text and metadata. Never share passwords. If you’re unsure what remains, type the date instead.

</details>

<details>
<summary>Optional public lookup for insurer contacts</summary>

A permitted contact search uses only the public company, country and generic service. Claude matches the product locally. Web tools and sites can receive public queries and request metadata. Keep policy values and personal details out of searches. If Claude can’t confirm the insurer, it should omit branding and contacts and use only approved neutral information.

Check the official source, purpose and check date in chat. Compare emergency numbers independently with your policy. Verified links open external services with their own privacy practices. Phone and email remain text unless your device supports a dialer or a blank email composer. [Browse Thai insurer sources](plugins/insurance-card-widget/skills/insurance-card-widget/references/insurers.md).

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

After [setup step 1](#install-on-the-web-or-desktop), skip the marketplace. Download the [skill ZIP](dist/insurance-card-widget.zip) and leave it zipped. In **Customize → Skills** (or **Plugins**), select **Add → Upload skill**. If that option is missing, use [Upload plugin](https://claude.com/docs/skills/how-to#upload-the-skill). Select the ZIP and make sure the skill is enabled.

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

Found a missing contact row or a date Claude misreads? [Open an issue](https://github.com/4velinux/insurance-widget/issues) with a **fictional example only**. To add a policy type or an official insurer source, see [Contributing](CONTRIBUTING.md).

## 📄 License

[MIT](LICENSE). Independent project by [Pedro Avelino](https://www.linkedin.com/in/pedroavelino/) ([GitHub](https://github.com/4velinux)). No endorsement by Anthropic or any insurer.

<div align="center">

☕ **If this saved you a hunt through your inbox, [buy me a coffee on Ko-fi](https://ko-fi.com/psavasp).**

</div>
