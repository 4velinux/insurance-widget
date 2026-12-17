# Insurance card widget

Turn a payment deadline or coverage end date into a personal reminder. Claude asks you to review the fields, then confirm which contacts to include or skip. Keep your original policy for proof of coverage.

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

## What happens to your data

Anthropic processes your chat and attachments in the cloud under your account settings. Start with a neutral label and date. If you share a policy excerpt, PDF or photo, permanently redact identifiers and medical details first. The skill has no server or storage of its own and reads no connected inboxes or drives.

With separate permission, Claude’s web tools can look up official website colors using only the public provider and region, or check contacts using public insurer, country and service. It checks public pages, styles or vector colors during creation. Skip either or both. Review the sources, chosen colors or local fallback and any contacts before the second approval. Searches exclude personal details and policy values. The widget makes no background requests. Opening an approved link takes you to an external site with its own privacy practices.

Anyone who sees your screen can read the card. Android launchers can also access it. Removing the widget leaves the chat and artifact in your account.

Read the [privacy notice](PRIVACY.md) before sharing any details. The skill consists of instructions and a readable rendering example. There are no install scripts, hooks or servers. The mobile widget uses local date and layout logic and supported user-initiated actions only.

## Update and troubleshoot

Update the plugin or replace the ZIP and keep one copy enabled. In the original regular mobile chat, ask to rebuild using the 0.3.0 template. Reconfirm both steps. Reuse your approved color recipe or choose local colors. Existing widgets need regeneration. Review Update if offered. If text clips, enlarge the widget and ask Claude to reflow facts without scrolling. System tint can override the palette. Locked, shared and small Apple layouts use only a neutral reminder.

[Report an issue](https://github.com/4velinux/insurance-widget/issues) using fictional details only.
