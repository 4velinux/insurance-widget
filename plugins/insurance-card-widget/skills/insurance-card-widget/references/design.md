# Card design

## Layout and visibility

Use [the template](template.md) for every size. One continuous saturated field, one bundled silhouette beside the approved category title, event and exact date, one compact deep ink facts grid, then labeled contacts and strong actions. Never generate generic stacked dark panels, a progress slider, scrolling facts or an isolated giant day count. No wallpaper access, logos or remote artwork.

- **Restricted** (locked, shared, uncertain, small Apple or neutral-only request) — only “Reminder” and “N days”, “Today”, “Past date” or “No date”. No revealing colors, art, facts, dates on screen, actions or identifiers. If size isolation is uncertain, make every size restricted.
- **Private Home Screen** — size by usable space after padding and font scaling. Use the policy type's picture and shortcut from [policy types](policy-types.md) only where approved. The approved policy number is a core field across all types and private sizes. Show it in full by default with a label, wrap without added punctuation and keep the exact text visible without taps or scrolling. Preserve explicit masking and omission. Free space from extras before changing the core layout. Prioritize one verified messenger or Contact with the bright accent. Keep assistance accessible as a button or labeled number, followed by Claims and distinct category help. Use the private expanded page for secondary contacts. Each button has a short text label and matching high-contrast line icon from the template. Drop unsupported icons and use plain contact text for unsupported actions. Never imply a claim was filed. No sample data, dead buttons, fabricated service, unsupported gestures or invented destinations.

## Contrast

Checked neutral pair #FFFFFF on #173247 (13.26:1). Use solid color behind every glyph. Reserve space beside the title for the transparent symbol. The same card field must show around and through its strokes. Match the main silhouette to onField for the same contrast as the title. Cyan and vermilion are decorative. Keep the approved category legible independently of either accent.

For custom colors compute WCAG relative luminance. Divide each sRGB channel by 255. For c ≤ 0.04045 use c/12.92, otherwise ((c + 0.055)/1.055)^2.4. Combine linear channels as 0.2126R + 0.7152G + 0.0722B. Divide lighter luminance plus 0.05 by darker luminance plus 0.05. Require at least 4.5:1 before rounding, including labels and controls. For text over glass or a gradient, measure the worst final composited background behind the text in each size and state. If that can't be checked or fails, use the checked neutral pair.

At handover report the minimum ratio and colors tested, distinguishing calculated design contrast from actual rendered measurements. Never claim a screen test without one. For plain text previews say contrast depends on the viewer.

## Dates and payment

Use local calendar days, recalculated on refresh. Refresh may lag. Keep the absolute date visible where safe. Give textual status, independent of color.

1. If the confirmed last covered day has passed, show “Cover ended”. On that day use “Cover ends today”. Ask if the end boundary is unclear.
2. Otherwise select the earlier of unpaid due date and cover end. For ties show both events. With neither, show “No date”. Paid in full removes the payment event only.
3. For payment use “Overdue” for past dates, “Due today”, “Due in N days” for future payments (singular for 1). For future expiry say “Cover ends in N days”. In restricted mode substitute only the neutral labels above.

Offer “Mark as paid” only where supported on an unrestricted layout with confirmation and Undo. It updates the card alone and pays nothing. Ask for the actual amount and currency or omit the old amount. Preview and confirm the next date from the known interval. Ask for an explicit date for irregular schedules, month-end ambiguity or missing intervals. Never roll past cover end or invent another installment for a final payment. Undo restores both date and amount. If unsupported, offer an update through the original chat and review changed fields once.
