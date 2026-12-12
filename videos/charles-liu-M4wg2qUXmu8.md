# Charles Liu: "How many of these does your site already do?" (17 design polish tips)

- URL: https://youtube.com/shorts/M4wg2qUXmu8
- Channel: Charles Liu (@charles.unemployed). Uploaded 2026-12-12 (YouTube metadata). 38 s. Added 2026-12-12 as a reference at Tales's request ("I feel this is utile for us, add for the repo please as a reference").
- Raw material: [source folder](../sources/charles-liu-M4wg2qUXmu8/README.md), [captions](../sources/charles-liu-M4wg2qUXmu8/transcript.en.txt).
- Transcript: available (English auto-captions, spoken list). The exact tip names and the "why" labels come from the on-screen checklist and Before/After cards, checked from keyframes.

## Script (auto-captions, lightly tidied, names corrected from the screen)

> Hey Claude, I really don't want my vibecoded website to look vibecoded. So please use fewer alignment lines. Add meta tags and a preview image. Don't let animations drop below 24 fps. Keep all shades the same hue. Never let button text wrap. Use eased gradients, not linear ones. Use slashed zeros in code. Fade overlapping things as one group. Let highlights stick out past the text. Use my design system. Never remove the focus ring. Make sure nothing scrolls sideways. No thin fonts on small text. Show urgency in words. Don't just use red. Use svh so pages don't jump on mobile. Tint shadows on color backgrounds and hang quote marks outside the text. And please, as usual, make no mistakes.

## The 17 tips, checked against our rules

| # | Tip (on screen) | Demo label (on screen) | Already covered? |
|---|---|---|---|
| 1 | Fewer alignment lines | "One stray edge is what looks off" (a dot off the column guides) | Partly [UI-4](../principles/ui-craft.md) (4 px grid). New angle: count the distinct left edges |
| 2 | Meta tags + preview image | "It's what Google and group chats show" | No. Share/SEO detail, not visual craft |
| 3 | 24 fps or more | "Below that, motion looks choppy" (10 fps vs 60 fps) | Partly [MOT-7](../principles/motion.md) (animate transform/opacity) |
| 4 | All shades the same hue | "Mixed grays are a common AI tell" | No |
| 5 | Buttons on one line | "Long labels break on small phones" | Partly handoff (no 3-line wraps in price rows), [UI-41](../principles/ui-craft.md) |
| 6 | Eased gradients | "Straight fades leave a hard line" | Partly [UI-27](../principles/ui-craft.md)/[UI-28](../principles/ui-craft.md) (wall fades) |
| 7 | Slashed zeros in code | "So nobody mixes up 0 and O" | Not relevant (no code shown to users) |
| 8 | Fade overlaps as a group | "Fading each one reveals the overlaps" (avatar stack) | No |
| 9 | Highlights stick out | "Or the active row jumps sideways" (sidebar active row) | No, small detail |
| 10 | Use my design system | "Keep the meaning, change the shade" (success/error keep colours) | [UI-3](../principles/ui-craft.md) tokens only |
| 11 | Keep the focus ring | "Keyboard users lose their place" | [A11Y-6](../principles/accessibility.md), [UI-6](../principles/ui-craft.md) |
| 12 | Nothing scrolls sideways | "Otherwise the page wiggles on phones" | Handoff checklist (no horizontal scroll at 360/320) |
| 13 | No thin small text | "Thin strokes vanish at small sizes" | No |
| 14 | Urgency in words | "Not everyone can see red" ("Due Aug 9" → "Past due") | [A11Y-9](../principles/accessibility.md) (don't rely on red borders alone) |
| 15 | Full screens in svh | "Hiding the address bar moves nothing" | No |
| 16 | Tint shadows on color | "Gray shadows look dirty on color" | No |
| 17 | Hang the quote marks | "Then every line starts on one edge" | No, only for pull quotes |

## Takeaways folded into [../principles/](../principles/)

- [UI-42](../principles/ui-craft.md) new: pre-publish polish checklist from this Short (alignment edges, one hue per neutral ramp, button labels on one line, no sideways scroll, no thin small text, tinted shadows, eased fades, group fades, svh, share preview).
- [UI-5](../principles/ui-craft.md) extended: small text is never set in a thin weight.
- [UI-41](../principles/ui-craft.md) extended: also check that nothing scrolls sideways and button labels stay on one line at 320–360 px.
- [MOT-7](../principles/motion.md) extended: keep motion smooth (24 fps or better); animate transform/opacity so it stays on the compositor.
- Already covered, not duplicated: design-system tokens (UI-3), focus ring (A11Y-6), urgency not by red alone (A11Y-9).

## Verdict for LucraCalda

Useful as a review checklist, not as new direction. Most tips are small finishing details that match the Wave 3 visual reviews (clipped inputs, sideways overflow at 200% text). Use UI-42 as the last pass before a screen is handed off. LucraCalda has no code blocks, so tip 7 is skipped; hanging quote marks only matter if a testimonial or quote is designed.
