# Nick Automates: "The 5 Best Free Claude Design Plugins for 10x Better AI Designs in Claude Code"

- URL: https://youtube.com/shorts/4IYe3bZytgs
- Channel: Nick Automates. Uploaded 2026-12-02. Absorbed 2026-12-06.
- Raw material: [transcript](../sources/nick-automates-4IYe3bZytgs/transcript.en.txt), [source README](../sources/nick-automates-4IYe3bZytgs/README.md). Full vetting with links, licenses and install commands: [../sources/design-tools/NOTES.md](../sources/design-tools/NOTES.md).

## Script (auto-captions)

> Claude can now design websites like a pro and all it takes are five free plugins. The first is Astryx, the design system Meta built for over 13,000 of its own apps, so Claude designs with the same components and systems Meta's engineers use. The second is Hallmark with over 40,000 stars on GitHub, which gives Claude 50 premium design themes to build from, so nothing it makes will ever look vibe coded again. The third is 21st.dev MCP, which gives Claude access to over 10,000 premium UI components and templates. The fourth is Hairline, which teaches Claude the 10 design rules behind those clean line animations that react to your cursor. And finally Unslop, which goes through your finished project, catches every telltale sign of AI design, and rebuilds each screen in nine steps just like a real designer.

## The five tools (checked 2026-12-06; details in NOTES.md)

| Tool | Official source | License | Verdict |
|---|---|---|---|
| Astryx | https://github.com/meta/astryx | MIT | Adopt partly: read the design specs; do not install the React 19 + StyleX library (Solid stack). |
| Hallmark | https://github.com/Nutlope/hallmark | MIT | Adopt partly: Floor + anti-slop gates as a checklist; never deal its 50 themes onto LucraCalda. Optional `TOGETHER_API_KEY` would be a spend: no. |
| 21st.dev MCP | https://21st.dev/mcp, https://github.com/21st-dev/magic-mcp | ISC (proxy); catalog needs an API key | Inspiration only (Tales, 2026-12-06): search/browse is free; never call paid `get_component` or 21st AI generation. |
| Hairline | https://github.com/lucasmarkes/hairline | MIT | Adopt partly: the ten rules as motion/craft principles; no pointer figures in a mobile app. |
| Unslop | https://github.com/heydamir/unslop | CC BY 4.0 (credit Damir Sokolovsky) | Adopt: audit + five-line direction + nine passes as a Designer checklist. |

## Takeaways (folded into [../principles/](../principles/))

1. Audit for AI-design tells before any change, then write a five-line direction and stop: [anti-slop-audit.md](../principles/anti-slop-audit.md) ANT-1, ANT-11; [process.md](../principles/process.md) PRO-7, PRO-8.
2. Hairline's ten rules: [motion.md](../principles/motion.md) MOT-6, MOT-10, MOT-11, MOT-18.
3. Hallmark's Floor (no `transition: all`, no layout animation, `:focus-visible`, `prefers-reduced-motion`, tokens only, no invented metrics): [ui-craft.md](../principles/ui-craft.md) UI-3, UI-6; [anti-slop-audit.md](../principles/anti-slop-audit.md) ANT-8.
4. Astryx design specs (states, reduced motion, 16px mobile inputs): [ui-craft.md](../principles/ui-craft.md) UI-20; [accessibility.md](../principles/accessibility.md) A11Y-7.
5. Adapt, don't obey: LucraCalda's warm canvas, Fraunces headings and greeting title are brand, not slop: [anti-slop-audit.md](../principles/anti-slop-audit.md) ANT-9.
