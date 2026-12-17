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

Only if you request contact verification, Claude uses its web tools to search by public insurer name, country and service and check public websites. Searches exclude personal details and policy values. The widget makes no background requests. Opening an approved link takes you to an external site with its own privacy practices.

Anyone who sees your screen can read the card. Android launchers can also access it. Removing the widget leaves the chat and artifact in your account.

[Report an issue](https://github.com/4velinux/insurance-widget/issues) using fictional details only.
