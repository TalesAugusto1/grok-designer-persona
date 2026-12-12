# Charles Liu: "20 high craft transitions AI won't do unless you ask"

- URL: https://youtube.com/shorts/_RPqazVE9H0
- Channel: Charles Liu (@charles.unemployed). Uploaded 2026-12-11 (YouTube metadata). 26 s. Description: "IB: Jakub Antalik". Added 2026-12-12 as a reference at Tales's request.
- Raw material: [source folder](../sources/charles-liu-_RPqazVE9H0/README.md), [captions](../sources/charles-liu-_RPqazVE9H0/transcript.en.txt).
- Transcript: available but only names the 20 transitions (auto-captions). The useful detail is visual: each demo has a "Notice …" caption, read from keyframes.

## The 20 transitions (on-screen list) and what the demo points at

| # | Transition | Demo caption ("Notice …") | Fit for LucraCalda |
|---|---|---|---|
| 1 | 3D tilt | the glare under the cursor | Marketing/landing only, pointer devices ([MOT-19](../principles/motion.md)); skip in the app |
| 2 | Number pop-in | the staggered digits | Price ticket / live totals, with tabular figures ([UI-5](../principles/ui-craft.md)) |
| 3 | Text state swaps | the soft blur | Button label changes (Salvar → Salvando) without width jump ([UI-6](../principles/ui-craft.md), [UI-12](../principles/ui-craft.md)) |
| 4 | Confetti burst | it lands on the button | Rare success only (first recipe saved); not on frequent actions ([MOT-1](../principles/motion.md)) |
| 5 | Gooey plus reveal | the liquid stretch | Off-brand for a calm pricing tool; skip |
| 6 | Icon swap | the scale and blur, then the heavy blur | Menu ↔ close, copy ↔ check |
| 7 | Success check | (no caption read in the sampled frames) | Saved / Pro activated confirmation |
| 8 | Avatar group hover | neighbours lifting too | Not relevant (no avatar groups) |
| 9 | Card stack hover | the spring overshoot | Template gallery could fan on hover, pointer only |
| 10 | Error state shake | the smaller last shake | Validation error on a field, gentle, with the message in words ([A11Y-9](../principles/accessibility.md)) |
| 11 | Input clear with dissolve | the blurred cross-fade | Search/clear in lists |
| 12 | Skeleton loader and reveal | the shadow under each word | Loading recipe lists; content must still read at rest ([A11Y-11](../principles/accessibility.md)) |
| 13 | Text reveal | the second line trailing | Landing headline, once ([MOT-9](../principles/motion.md)) |
| 14 | Shimmer text | the soft-edged sweep | Loading copy only; decorative shimmer on headings is a slop risk |
| 15 | Organic shimmer | the edge glow | Same caution as 14 |
| 16 | Dropdown menu morph | it grows from the button | Selects/menus, transform origin at the trigger |
| 17 | Toast open/close | it leaves faster than it arrives | Saved/erro toasts; asymmetric timing ([MOT-13](../principles/motion.md)) |
| 18 | Like button | the scattered particles | Not relevant |
| 19 | Learn more hover | the arrow coming up | Landing links, pointer only |
| 20 | Checkbox check | the check drawing itself | Ingredient/task checkboxes |

## Takeaways folded into [../principles/](../principles/)

- [MOT-25](../principles/motion.md) new: name the micro-transition when asking an AI or Dev for it, and pick from a short catalogue that fits the product; decorative effects stay rare and pointer-gated.

## Verdict for LucraCalda

Medium value as a vocabulary list: it gives names for transitions to ask for ("text state swap with soft blur", "success check that draws itself") instead of "add animation". Best candidates: number pop-in on the price ticket, text state swaps on buttons, success check after saving, error shake on invalid fields, toast timing, skeleton reveal for lists. Skip gooey, shimmer decoration, 3D tilt in the app, avatar and like effects. Every pick still follows MOT-1 (frequency), MOT-4 (durations), MOT-7 and A11Y-4 (reduced motion). No tool to install.
