# Insurance card widget

Turn a payment deadline or coverage end date into a personal reminder. Review the private fields and optional lookup permissions together. Claude chooses actions and icons automatically. Keep your original policy for proof of coverage.

## Get started

Add **insurance-card-widget** in Claude’s Plugins and enable **Code execution and file creation** in Settings → Capabilities. For a Home Screen widget, open a regular chat in the supported Claude mobile app with the same account. In Claude Code, or if widget creation is unavailable, ask for a static text preview and a prompt to try on mobile.

For a local preview in Claude Code, install the plugin in a session with this command.

```text
/plugin install insurance-card-widget --marketplace 4velinux/insurance-widget
```

Try one of these examples with fictional details.

- “Make an Android Home Screen reminder for a payment due 30 June 2027. Skip contacts.”
- “Preview a car insurance card in text. Coverage ends 1 October 2027. Hide the amount.”
- “Update my iPad reminder for a shared screen. Payment is due 15 May 2027. Show only a generic label and countdown.”
- “Try private motorbike insurance with fictional policy DEMO-107, due 10 January 2027. Use the sport bike and local colors. Skip all searches.”

Nine transparent silhouettes sit directly on the card color. Light backgrounds use dark vector strokes. On private cards Claude uses the approved category name with a bundled symbol where supported. If the widget builder cannot embed a PNG, ask for the compact drawing or category title alone. The artwork needs no web access. Check the actual result on your device.

## How actions work

One verified official messenger for your insurer, product and region comes first, with a speech bubble and the actual channel name. Without one, look for **Contact** or an explanation of what is unavailable. Claude uses supplied verified service details or a permitted public check. A phone number alone never implies WhatsApp. You can request a specific channel, change the order or skip contacts.

Look for Call assistance, Claims and relevant help such as Roadside or Hospitals. Each supported button has a short label and a matching line icon where available. Large private cards show the verified assistance number alongside the approved policy number even when Call assistance is available. Compact layouts keep the primary channel and assistance number handy. Secondary details such as Email and Website can appear on the expanded page or in chat. Unsupported actions appear as plain text. Opening a destination needs your tap and any app permissions. Nothing is sent automatically.

## What happens to your data

Anthropic processes your chat and attachments in the cloud under your account settings. Start with a neutral label and date. If you share a policy excerpt, PDF or photo, permanently redact identifiers and medical details first. The skill has no server or storage of its own and reads no connected inboxes or drives.

A policy number is optional. Type it separately if you want it included. Private Home Screen cards and previews default to the full supplied number after review. Anyone who sees or captures the screen can read it. Ask to mask or omit it before approval. Existing choices carry over on rebuild. Missing digits are never guessed. Locked, shared, uncertain and small Apple layouts show only a neutral reminder. Keep identifiers out of searches, links and external services.

With separate permission, Claude’s web tools can look up official website colors using only the public provider and region, or check contacts using public insurer, country and service. It checks public pages, styles or vector colors during creation. Skip either or both. Claude reports sources, colors and omissions with the result. Searches exclude personal details and policy values. The widget makes no background requests. Opening an approved link takes you to an external site with its own privacy practices.

Anyone who sees your screen can read the card. Android launchers can also access it. Removing the widget leaves the chat and artifact in your account.

Read the [privacy notice](PRIVACY.md) before sharing any details. The skill consists of instructions, local images and a readable rendering example. There are no install scripts, hooks or servers. The mobile widget uses local date and layout logic and supported user-initiated actions only.

## Update and troubleshoot

Update the plugin or replace the ZIP and keep one copy enabled. In the original regular mobile chat, ask to rebuild using the 0.6.0 template. Review changed private fields and any new permissions. Reuse your approved color recipe or choose local colors. Existing widgets need regeneration. Review Update if offered. If text clips, enlarge the widget and ask Claude to reflow facts without scrolling. System tint can override the palette. Locked, shared and small Apple layouts use only a neutral reminder.

[Report an issue](https://github.com/4velinux/insurance-widget/issues) using fictional details only.
