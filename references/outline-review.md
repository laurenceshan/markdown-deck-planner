# Slide count, outline feedback, and confirmation

## Stage A: Recommend a count from the material

Read the actual source before recommending a specific total N. Consider:

- Length and independent communication tasks: key points, evidence, options, risks, and decisions that need separate explanations. Combine repeated statements.
- Exhibit complexity: architecture depth and node count, process branches, table dimensions, and time span. Complex material may need an overview plus detail slides.
- Reading mode: retain necessary explanations in a business reading deck; use less on-slide text and more speaker notes for a presenter-led deck. Neither mode permits unlimited content per slide.
- Preservation needs: give important evidence, assumptions, conditions, and risks a destination in the body, notes, or appendix.
- User/template constraints: honor an explicit total, cap, cover/closing requirement, or heading-to-slide mapping. Explain necessary tradeoffs when constraints conflict with the material.

Do not impose a default range such as 8-12 slides. Do not apply a fixed words-per-slide formula or equate headings with slides. Do not force all six visual types into a deck. Recommend a specific count supported by a complete outline, not just a broad range.

## Submit a reviewable proposal

Create `outline-proposal.md` and show its core table in the conversation. Include:

1. Input, purpose, audience, and reading mode, with any material planning defaults.
2. Recommended total N and counts for covers, dividers, content, appendices, and closing slides. Their sum must equal N.
3. Rationale: independent themes, complex exhibits, proposed combinations/splits, and where important detail will be retained.
4. A slide table: number, section/role, suggested title, core content or purpose, and proposed visual type.
5. Missing information and tradeoffs: material assigned to notes/appendices or omitted, and business facts still unknown. Do not invent facts to fill the proposal.
6. Proposal version, confirmation state (awaiting feedback / awaiting confirmation / confirmed), and a place for the confirmation record.

The initial state is awaiting feedback and the confirmation record says "No user confirmation yet." Deliver only this planning preview. **Do not generate the detailed `deck-plan.json` or `deck-plan.md` yet.** A complete plan labeled `draft` does not bypass outline confirmation.

Use a self-contained question, for example: "I recommend N slides (one cover, X content slides, and Y appendices), with the outline above. Please confirm this count and structure, or specify pages to add, remove, combine, split, or reorder." Use an asynchronous input tool when available. Without a reply, keep confirmation pending. Elapsed time, a preselected option, silence, or a generic request to plan are not approval of an unseen outline.

## Stage B: Incorporate feedback

- The user explicitly accepts the current count and outline: record the version and their words, then generate without asking again.
- The user only says "make it N slides": revise the N-slide outline and obtain confirmation of that specific allocation.
- The user suggests structural changes without asking to proceed: return the revised outline and a change summary, then confirm that version.
- The user says "combine slides 2 and 3, keep the rest, and generate": the concrete revision is authorized. Update the count/outline, record the instruction, and proceed without another identical question.
- The user confirms only the count: obtain acceptance of the outline as well. If they accept the outline but total/cover counting remains ambiguous, resolve the count before continuing.
- The current conversation already contains a clearly confirmed full outline and count: reuse that authorization. Do not repeat the question merely to perform the workflow.

Save the outline version, specific count, actual confirmation words, and revision summary. Record a real conversation locator if available; never invent message IDs or dates. An example's confirmation description is not authorization from a real user.

## Stage C: Generate the plan

Generate detailed copy, visual semantics, notes, sources, and coverage from the confirmed outline. Set `page_policy.exact=N`, `target_min=N`, and `target_max=N`; retain any user-specified `maximum`. Compare topics, sections, and order with the confirmed version.

Outline confirmation approves content organization. It does not approve business prices, dates, staffing, or every recommendation. Preserve unresolved business information in `open_questions`/`claims`; the final plan may remain a `draft`.

Wording, labels, density, and citations may be refined within the confirmed structure. If a new finding requires adding/removing slides or changing major sections/topics/order, explain the impact and obtain confirmation of the concrete revision before producing the updated plan. The same applies when a renderer proposes structural changes.
