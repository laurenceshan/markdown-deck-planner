# Handoff to a presentation renderer

This skill plans content without binding to a specific PPT API. On first integration, check that the renderer can read deck-plan 1.0, preserve order, and support the six visual types and editable elements. If not, add an adapter; passing JSON alone does not establish compatibility.

The user must have confirmed the specific count and outline before final generation. Keep that record in `outline-proposal.md`. The generated order, sections, and topics should match the confirmed version; business completeness may still be `draft`.

Suggested handoff prompt:

```text
Create a presentation using deck-plan.json (schema_version=1.0) as the content contract.
Use deck-plan.md for review only; JSON is the source of truth.
Generate the user-confirmed total in page_policy.exact. Preserve slide order, roles, main titles, facts, visual relationships, notes, and sources.
Use my template for fonts, colors, geometry, and branding. layout_hint is only a suggestion.
Preserve proposal/assumption/target wording in claims; do not upgrade these to established facts.
Use editable native shapes, connectors, and tables. Preserve metric values, units, and periods.
Do not add edges from spatial adjacency, dependencies from task order, or invented dates or values.
For status=draft, identify relevant open_questions. Non-blocking gaps may remain in a clearly labeled discussion draft; resolve blocking issues first.
Put source locators and claim classifications in speaker notes; retain audience-relevant limitations on the slide.
If a slide cannot fit or an editable structure is unsupported, identify the slide and propose an adjustment. Obtain confirmation of a concrete change to the confirmed count or major structure before applying it.
Render and inspect the result for text fit, completeness, and editability. Plan validation does not replace visual review of the presentation.
```

For a Markdown-only renderer, the review can serve as a temporary bridge if its complete visual JSON blocks are retained. Editable reconstruction depends on the renderer's capabilities. If template pagination rules conflict with the confirmed outline, resolve the mapping explicitly rather than applying contradictory rules together.
