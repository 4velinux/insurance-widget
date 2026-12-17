# Card design

## Layout and visibility

Build a glass effect with a diagonal gradient, a pale highlight and an original translucent shape for the policy type. Keep decoration away from text. No wallpaper access or insurer artwork. Try deep teal to aqua for home, navy to blue for motor, or plum to lilac for other types.

Use the smallest amount of approved information that fits. Test larger text and truncation. Leave optional rows out before shrinking text. Never add fields to fill space.

- **Restricted** (locked, shared, uncertain or small Apple layout) — “Reminder” and “N days”, “Today”, “Past date” or “No date”. Use a plain shape. No other facts, actions, revealing colors or identifiers.
- **Small Android Home Screen** — approved label and countdown.
- **Medium or wide Home Screen** — add absolute date, product and masked suffix only when approved.
- **Large Home Screen** — room for an optional fact, confirmed amount paid and approved contacts. Use descriptive labels such as “Claims phone”. Show phone and email as text. Offer HTTPS buttons for verified web or chat pages only if supported. The app may ask before opening them.

## Contrast

For predictable contrast place all text on solid panels. Use #FFFFFF on #2B2736 or the reverse (14.52:1). Leave the gradient visible around the panels.

For custom colors compute WCAG relative luminance. Divide each sRGB channel by 255. For c ≤ 0.04045 use c/12.92, otherwise ((c + 0.055)/1.055)^2.4. Combine linear channels as 0.2126R + 0.7152G + 0.0722B. Divide lighter luminance plus 0.05 by darker luminance plus 0.05. Require at least 4.5:1 before rounding, including labels and controls. For text over glass or a gradient, measure the worst final composited background behind the text in each size and state. If that can't be checked or fails, use the solid pair.

At handover report the minimum ratio and colors tested, distinguishing calculated design contrast from actual rendered measurements. Never claim a screen test without one. For plain text previews say contrast depends on the viewer.

## Dates and payment

Use local calendar days, recalculated on refresh. Refresh may lag. Keep the absolute date visible where safe. Give textual status, independent of color.

1. If the confirmed last covered day has passed, show “Cover ended”. On that day use “Cover ends today”. Ask if the end boundary is unclear.
2. Otherwise select the earlier of unpaid due date and cover end. For ties show both events. With neither, show “No date”. Paid in full removes the payment event only.
3. For payment use “Overdue” for past dates, “Due today”, “Due this week” for 1–7 days, “Due soon” for 8–30 and “Due in N days” beyond. For future expiry say “Cover ends in N days”. In restricted mode substitute only the neutral labels above.

Offer “Mark as paid” only where supported on an unrestricted layout with confirmation and Undo. It updates the card alone and pays nothing. Ask for the actual amount and currency or omit the old amount. Preview and confirm the next date from the known interval. Ask for an explicit date for irregular schedules, month-end ambiguity or missing intervals. Never roll past cover end or invent another installment for a final payment. Undo restores both date and amount. If unsupported, offer an update through the original chat and repeat both approvals.
