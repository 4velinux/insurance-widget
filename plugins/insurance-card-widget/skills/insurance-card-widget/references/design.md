# Glass design

The person has asked for a glass look. When a widget builder asks for a named manner, it is glass.

Home screen widgets can't blur the wallpaper behind them. Paint the glass with gradients and translucent panels inside the card.

## Parts

- **Ground:** diagonal gradient in the insurer's main color, dark at top left to light at bottom right. One soft accent glow at bottom right, one faint light streak.
- **Head:** insurer name in strong type, policy type under it, product name, then the large countdown with its label. The picture sits on the right.
- **Facts panel:** white at about 82% opacity, fine white edge, corner radius 20, near-black text. First a thin bar for how much of the policy period has passed, then policy number, due date, amount paid and the useful extra.
- **Buttons:** Call, LINE, Email, Website. Call is solid white with dark brand-colored text. The others are dark glass: black at about 35%, fine white edge, white text.
- **Picture:** pale translucent shape, white edge, one highlight, one accent.

White text needs at least 4.5 to 1 contrast where it sits. Darken the gradient under the words, above all for orange, yellow and light blue.

## Colors

| Insurer | Dark | Main | Light | Accent |
|---|---|---|---|---|
| FWD | #8E3306 | #C9560F | #F79A4B | #FFD9B0 |
| Roojai | #072C5E | #0E57A3 | #3F93E0 | #FF6A2B |
| AXA | #0A0F5C | #1B2AA6 | #5468F0 | #FF5A6A |
| Neutral | #2B2736 | #57506B | #9C93B8 | #D9D2EA |
| Neutral, home | #053532 | #0B7068 | #52C2B2 | #FFC56B |

## Sizes

- **Small:** insurer, countdown, label, policy number.
- **Medium or wide:** product name, countdown, picture, policy number, due date, amount paid.
- **Large:** everything, with the bar, the useful extra and the four buttons.
- **Lock screen (iPhone):** insurer, countdown, last three characters of the policy number.

## Countdown

- Count whole local days and recalculate at midnight.
- Show the sooner of the next payment and the end of cover.
- Within 30 days add "Due soon", within 7 days "Due this week", past due "Overdue". Ended cover says "Cover ended". Never use color alone.
- "Mark as paid" moves the due date on by the confirmed payment interval and offers Undo. It changes only the card and pays nothing.
