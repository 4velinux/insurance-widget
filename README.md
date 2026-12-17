# Insurance card widget

Check **when your next payment is due, how much you’ve paid and when cover ends** without digging through old emails.

Give Claude a few details or a redacted policy from any insurer to make a Home Screen card. You can also add verified insurer contacts after you review them.

![Illustrated Home Screen card showing a payment due in 12 days on 29 December 2026, with the amount paid and cover end date shown separately.](docs/images/hero.png)

[Watch the 45-second silent demo](docs/demo.mp4) · [Open the 18-second GIF](docs/images/demo.gif)

[Set up Claude](#set-up-claude-once) · [Try a sample](#try-a-sample) · [Android](#android) · [iPhone or iPad](#iphone-or-ipad)

The illustrations use fictional policy details and a real insurer’s website. Layouts and controls vary by device.

## Set up Claude once

Custom widgets are in beta on **Claude Pro, Max and Ultra** personal plans. Use the latest Claude app and check your device.

- **[Android](https://support.claude.com/en/articles/18999073-make-your-own-home-screen-widgets-with-claude-for-android)** · Android 12+ with Android System WebView 140+.
- **[iPhone or iPad](https://support.claude.com/en/articles/18999074-make-your-own-home-screen-widgets-with-claude-for-ios)** · iOS 26.4+ or iPadOS 26.4+.

On the web or desktop, sign in with the same Claude account you use on your phone.

1. In **Settings → Capabilities**, turn on [Code execution and file creation](https://claude.com/docs/skills/overview) (also called **Create and edit files**).
2. Open [Plugins](https://claude.ai/plugins) and choose **Add → Add marketplace**. Enter `4velinux/insurance-widget`.
3. Review the [skill instructions](plugins/insurance-card-widget/skills/insurance-card-widget/SKILL.md) and add **insurance-card-widget**. You can now use the skill in [mobile chats](https://claude.com/docs/plugins/overview).

<details>
<summary>Prefer to upload just the skill?</summary>

After step 1, skip the marketplace. Download the [skill ZIP](dist/insurance-card-widget.zip) and leave it zipped. In **Customize → Skills** (or **Plugins**), select **Add → Upload skill**. If that option is missing, use [Upload plugin](https://claude.com/docs/skills/how-to#upload-the-skill). Select the ZIP and make sure the skill is enabled.

</details>

## Try a sample

Open a regular chat in the Claude mobile app. Widgets don’t work in incognito mode. Pick either fictional example and replace Android with your device.

**Anthropic processes messages and uploads in the cloud.** You can try the whole flow without sharing a policy or connecting your inbox.

### Just a date

```text
Use insurance-card-widget.
Make me a widget for my
Android Home Screen.
Payment due 30 June 2027.
Show only “Reminder” and
the days left.
Ask me to approve the date.
Then ask if I want to skip
contacts. Don’t search online.
```

Claude should **pause twice**. First, check that 30 June is the payment deadline. Then confirm you want no contacts.

Look for a card showing **Reminder** and the days left. On 23 June 2027 it would read **Reminder · 7 days**.

### A car insurance card

Use a larger widget for details you’re comfortable showing on your screen.

```text
Use insurance-card-widget.
Make a large car insurance
widget for my private
Android Home Screen.
I paid THB 4,800 last month.
Next payment due 1 June 2027.
Cover ends 31 August 2027.
Ask me to approve the fields.
Then ask me to confirm that
I want no contacts.
```

The card should show **THB 4,800 paid**, **payment due 1 June** and **cover through 31 August**. Check that Claude hasn’t assumed you owe another THB 4,800.

**No widget?** Check your [setup](#set-up-claude-once) and chat mode. If widget creation is unavailable, ask for a dated text preview and a prompt to try in the app. The preview won’t update or install on your phone.

## Add the custom widget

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

Small widgets can also appear in StandBy, CarPlay or on the iPad Lock Screen. Check each size and what’s visible while locked. Use only **Reminder** and a countdown on small, shared or locked displays.

## Make a card for your policy

Choose one policy from any insurer. Type only the fields you want or share a permanently redacted excerpt from an email, photo or PDF. You can leave out the policy number entirely. See the [Thai and English sample](examples/sample-policy.md).

- **Choose what’s visible.** On a private Home Screen, add the insurer, amount paid with currency, next payment date or last day of cover. Anyone nearby can read or photograph these details. On shared screens, stick to a neutral label and countdown. Don’t rely on automatic hiding.
- **Want the claims phone number?** If you opt in, Claude can check the insurer’s public website. Review the source, then approve only the verified contacts you want on the card.
- **Check the card at renewal.** Verify dates and amounts. Keep your policy as proof of cover. Refreshes can lag. Return to the original chat for changes and repeat both approvals. Where available, **Mark as paid** updates the reminder only. It makes no payment.

Your Claude account settings and retention rules apply. This project runs no server. The skill instructs Claude to skip inbox searches and keep policy details out of other AI and document services. Decline unexpected permissions.

<details>
<summary>Using an email excerpt, photo or PDF</summary>

Share only a permanently redacted excerpt. Remove names, addresses, policy and ID numbers, bank or card details, beneficiaries, medical information, barcodes, QR codes, hidden text and metadata. Never share passwords. If you’re unsure what remains, type the date instead.

</details>

<details>
<summary>Optional public lookup for insurer contacts</summary>

On a private, larger Home Screen card, you can request a public lookup using only the insurer’s name, country and service. Check the insurer’s legal name, official source and final domain before the second approval. Verify emergency numbers independently against your policy. Approve only entries marked **Verified**. If Claude can’t confirm the insurer, correct it, try later or choose a generic reminder without contacts.

Phone and email appear as text. Supported website and chat buttons open HTTPS pages with their own privacy practices. [See a sample approval](docs/images/tap.png) or [browse Thai insurer sources](plugins/insurance-card-widget/skills/insurance-card-widget/references/insurers.md).

</details>

<details>
<summary>What stays on your devices and in Claude</summary>

Claude limits sharing, but the widget can appear on your other signed-in devices. Removing it from the Home Screen leaves the artifact and chat. Deleting the artifact can still leave copies in chat. Changes entered in the widget don’t sync or get backed up and can disappear on sign-out.

</details>

## Claude Code

For a static preview, run these commands in your terminal. This local install doesn’t add the plugin to your Claude app account or put a widget on your phone.

```sh
claude plugin marketplace add 4velinux/insurance-widget
claude plugin install insurance-card-widget@insurance-card-widget-marketplace
```

Start a fresh Claude Code session, run `/insurance-card-widget:insurance-card-widget` and request a text preview with the [sample policy](examples/sample-policy.md).

---

[Policy types](plugins/insurance-card-widget/skills/insurance-card-widget/references/policy-types.md) · [Checks and device test plan](docs/verification.md) · [Report an issue](https://github.com/4velinux/insurance-widget/issues) (fictional data only) · [Contribute](CONTRIBUTING.md) · [MIT license](LICENSE)

Independent project by Pedro. No endorsement by Anthropic or any insurer.

If this helped you, [support my open-source work on Ko-fi](https://ko-fi.com/psavasp).
