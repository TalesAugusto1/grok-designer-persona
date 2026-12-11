# Kobi Explains: "Small details that make an app feel expensive"

- URL: https://youtube.com/shorts/GYfdEJm8BWY
- Channel: Kobi Explains. Uploaded 2026-12-11 (YouTube metadata). 66 s. Absorbed 2026-12-10 at Tales's request ("Absorb usefull content please").
- Raw material: [source folder](../sources/kobi-explains-GYfdEJm8BWY/README.md), [captions](../sources/kobi-explains-GYfdEJm8BWY/transcript.en.txt).

## Script (auto-captions, lightly tidied)

> You built an app with AI, but it feels like a prototype. Five small details make your app feel expensive, and the last one most people miss. Five, **useOptimistic**. Update the UI the second a user clicks before the server answers. If the request fails, React rolls it back. Four, **View Transition API**. Instead of abrupt page cuts, morph elements smoothly between routes using native browser animations. Three, **font-variant-numeric** with tabular numbers. Standard numbers have different widths, so counters jiggle as they change. Tabular figures fix that. Two, **text-wrap** set to balance or pretty. Stop leaving one lonely word hanging on your headlines. CSS balances the line lengths automatically. And the last one, **idempotent requests**. When a user double-clicks payment, sending an idempotency key guarantees Stripe only charges them once. Save this checklist for your next build.

## Claims checked (2026-12-10)

| Tip | Finding | LucraCalda status (repo `precifica-doces`, Solid 1.9 / SolidStart 1.0) |
|---|---|---|
| Optimistic UI | Real pattern. `useOptimistic` is React 19 only. Solid 1.9 has no built-in optimistic primitive; `@solidjs/router` actions (`useAction`, `useSubmission`) can do it by hand. Solid 2's `createOptimistic` / `action` auto-revert, but that is a major upgrade, not a drop-in. Rollback must also tell the user (an error toast or inline message), which the video doesn't mention. | Not checked in code. Candidate for low-risk edits: ingredient price quick-edit, inline edits, toggles. |
| View Transition API | Same-document transitions are Baseline newly available since 2025-10-14 (Firefox 144). Cross-document: Chrome 126+, Safari 18.2+; Firefox only partial until 162. Always gate with `prefers-reduced-motion`. | Not used in `src/`. Fits list → detail morphs (recipe row → recipe page) as progressive enhancement. |
| Tabular numbers | Correct and already our rule ([UI-5](../principles/ui-craft.md)). | Already used widely (`tabular-nums` in inputs, MarginRing, ProfitChip, billing, onboarding). |
| `text-wrap: balance` / `pretty` | `balance` is widely supported (Chrome 114+, Safari 17.5+, Firefox 121+). `pretty` is **not** in Firefox (Chrome 117+, Safari 26+), so it is a progressive enhancement; Firefox just ignores it. `balance` is for short headings (limited to a few lines); `pretty` is for paragraphs (avoids a single word on the last line). Don't `balance` long body text. | Not used in `src/`. Cheap win for landing and empty-state headlines in Fraunces. |
| Idempotent requests | Correct, but it is backend work, not a UI detail. LucraCalda pays through Mercado Pago, not Stripe; MP has its own `X-Idempotency-Key` header for write requests. The UI side is ours: lock the pay/save button after the first tap, keep its width, show progress ([UI-6](../principles/ui-craft.md), [UI-34](../principles/ui-craft.md)). | Dev/backend question; not verified. |

## Takeaways worth keeping (folded into [../principles/](../principles/))

- [UI-5](../principles/ui-craft.md) extended: tabular figures also on any number that changes in place (counters, count-ups, live totals), so it doesn't jiggle.
- [UI-6](../principles/ui-craft.md) extended: money or irreversible actions lock on the first tap; the server must treat a repeat as the same request.
- [UI-39](../principles/ui-craft.md) new: balanced headlines, pretty paragraphs, no orphan words.
- [UI-40](../principles/ui-craft.md) new: optimistic updates only for low-risk reversible actions, with a visible rollback.
- [MOT-24](../principles/motion.md) new: shared-element view transitions between related screens, short, progressive, off for reduced motion.

No tool or skill to install; all five are platform features. Nothing was installed and no money was spent.
