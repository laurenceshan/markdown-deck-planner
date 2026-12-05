# Content planning rules

## Understand the purpose

Identify what the audience needs to understand, compare, or decide. A business reading deck should stand on its own, retaining scope, necessary explanations, and sources without copying the document wholesale. If the audience is unspecified, an adjustable default is "decision-makers familiar with the business but not involved in writing the source." Record it as an assumption; ask if the choice materially changes technical depth or the conclusion.

A useful, optional sequence is problem/context -> evidence -> solution/mechanism -> implementation -> risks/decisions. Research, training, and retrospective material may need a different narrative. Never invent ROI, competitors, durations, or recommendations to fill a structure.

## Allocate slides

Give each slide a purpose and one main communication task. Important content receives space first; supporting detail can go into notes or appendices. Markdown H2 headings are not fixed slide boundaries unless the user requests a one-to-one mapping.

- `cover`: subject and necessary context.
- `content`: one main subject or finding with supporting evidence; a diagram or process may be the primary exhibit.
- `section`: include only when navigation benefits the reader.
- `appendix`: supporting detail that should remain available.
- `closing`: include when the brief/template calls for it; do not automatically add a thank-you slide.

There is no default count range. Start with independent communication tasks, then allocate detail/appendix slides for complex visuals, full comparisons, or material that needs preservation. Add covers and navigation where needed. Length and heading count are clues: repeated prose can be combined, while a short but complex architecture may need several slides. Recommend a specific count and complete outline, and follow [Outline review](outline-review.md) before proceeding.

For a hard total or cap, first propose an outline that can satisfy it. If key evidence and qualifications cannot fit, explain the conflict and offer choices involving splits, appendices, or notes. Do not silently exceed a cap or discard qualifications. The final plan must match the confirmed count and structure. Do not pad the deck or rely on tiny text to force a fit.

Judge capacity semantically, with character/word counts only as reminders. Keep titles concise. A slide often contains 2-4 information groups; excessive nodes or stages may need overview and detail. Business reading slides may use explanatory paragraphs; presenter-led slides favor shorter phrases and notes. Do not force variety through unnecessary visuals.

## Facts, reasoning, and missing information

`fact` is a statement directly expressed by the source or accurately calculated from source data. Record a calculation's formula and scope in the claim's note. A fact classification does not mean the original author's statement was externally verified. `proposal` is a recommendation; `assumption` is an unverified premise used in planning.

"The source plans a Q1 launch" can be a fact about a plan; it is not evidence that the launch happened. An unsupported "expected 30% improvement" cannot be a fact. State causation only when the evidence establishes it; association alone is insufficient.

Use `null` or an open question for missing data. Do not replace missing values with zero. Preserve target/forecast language. Do not add a year to a partial date, or estimate a duration from general industry knowledge. If sources conflict, retain both claims and explain the impact rather than silently choosing one.

Proposals may be offered proactively but must remain traceable to proposal claims. Use `approval=requested` when the user has requested recommendations; otherwise use `pending` for a new business proposal. General planning defaults such as language, audience, or density may use `assumption` with `approval=default` and should be disclosed without repeated confirmation. Do not use `default` for substantive assumptions about budget, launch commitments, technical/business relationships, or durations.

## Incremental revisions

Preserve unaffected slide/source/claim IDs and recheck pagination, coverage, and dependencies. A local wording or value update within the confirmed structure may proceed directly. Adding/removing slides or changing section order or main topics requires confirmation of the concrete revision unless the user already explicitly authorized that revision and asked to proceed.

When source text changes, recheck line ranges and excerpts; a stable ID does not guarantee unchanged evidence. Renumber the entire plan only when a full rewrite is requested.

## Human review

Check that titles, body, visuals, and notes describe the same subject; omission reasons are reasonable; proposals do not masquerade as facts; and the evidence supports the claimed strength, timing, and outcome. Automated validation cannot replace this judgment.
