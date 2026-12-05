# deck-plan 1.0 contract

The authoritative structural definition is [deck-plan.schema.json](deck-plan.schema.json). This document explains its semantics. Required top-level fields:

| Field | Meaning |
|---|---|
| `schema_version` | Fixed at `1.0`; do not silently cross schema versions. |
| `status` | `draft` or `ready`; structurally valid plans can still be drafts. |
| `deck` | Title, language, audience, objective, reading mode, and total-slide constraints. |
| `narrative` | Thesis, key claim IDs, sections, and slide IDs. |
| `sources` | Important passages: ID, file, inclusive line range, and excerpt. |
| `claims` | Evidence, proposals, and assumptions behind the copy. |
| `slides` | Order, role, title kind, body, visual, notes, and references. |
| `coverage` | A destination or omission decision for each registered passage. |
| `open_questions` | Missing/conflicting information, affected slides, and blocking state. |

Arrays may be empty where the schema permits, but every slide needs at least one claim and one source. Source paths are relative to the input root; do not embed machine-specific absolute paths. Lines are 1-based and inclusive. An excerpt contains the complete selected lines, with LF-normalized newlines and no required final newline. Refresh positions after a source changes. Register passages relevant to the plan; coverage does not prove that all unregistered text was checked.

## Claims and references

A claim contains `id`, `text`, `kind`, `approval`, `source_refs`, and `note`.

- `kind`: `fact`, `proposal`, or `assumption`.
- `approval`: `not_applicable` for a fact; `requested` for a user-requested recommendation; `pending` for an unresolved item; `confirmed` for a user-confirmed item; `default` for an adjustable planning assumption.
- Facts need source references and `approval=not_applicable`. Proposals/assumptions may lack source evidence but need an explanatory note. `requested` does not turn an unverified claim into a fact. Use `default` only for ordinary planning settings, as described in Planning rules.
- A slide's `claim_ids` cover its finding title, body, and visual semantics. A visual element's claim IDs must be present in the parent slide.
- `title_kind=topic` names a subject; `finding` states a supported result. A finding requires `title_claim_ids`; a topic title may leave that list empty.
- `takeaway` may be null; do not manufacture a conclusion.
- A slide's `source_refs` include all sources used by its claims. Missing timeline times, Gantt dates, or metric values require an open question affecting that slide or the whole deck. The script checks reference inclusion, not whether evidence truly supports a statement.

## Body and visuals

Block kinds are `paragraph`, `bullets`, and `callout`. `heading` may be null; `items` is a text array; `claim_ids` identify supporting claims. A visual is null or one of `architecture`, `process`, `timeline`, `gantt`, `comparison`, and `metrics`. Use process decision nodes, conditional edges, and lanes for flowcharts.

The semantic fields must fully describe the visual. Optional `preview_mermaid` is a preview, not a second source of truth. `layout_hint` is a nullable semantic suggestion such as `diagram_with_notes`, not a pixel layout. Visuals use `render_mode=native_editable`; an unsupported renderer must report a fallback instead of silently substituting a screenshot.

## Count, confirmation, and status

Generate the final plan only after the user confirms the count and complete outline. Derive the recommendation from the actual content; there is no default count range. Before confirmation, use the separate `outline-proposal.md`, not an unapproved full deck-plan draft.

`page_policy` includes `target_min`, `target_max`, `exact`, and `maximum`; all count every slide role. New plans set `exact=N`, `target_min=N`, and `target_max=N` to the confirmed specific total. Set `maximum` only when the user specifies a cap; otherwise it is null. Exact count and cap must be compatible. The schema remains version 1.0 with its existing shape, so older plans remain structurally readable. Passing validation is not evidence of outline confirmation.

Record the outline version, the user's actual confirmation words, and revision summary in `outline-proposal.md`. The exact field enables numeric count validation. Compare topics, order, and confirmation authenticity against the outline and conversation manually, without adding incompatible fields to the PPT interface.

Outline approval and business approval are separate. `claims.approval` describes business recommendations/assumptions, not approval of the entire outline. Both draft and ready plans require outline confirmation first.

`ready` requires no open questions, no pending claims, and no structural errors. `draft` may retain unresolved information. A draft with a hard-count conflict can be saved as incomplete work, but it fails validation and must not be described as ready for rendering. Planning defaults and already-requested recommendations may coexist with ready status if their nature remains visible. Ready does not mean external facts were verified, slides were rendered, or business commitments were approved.

## Validation report

The validator produces a report; the plan has no self-assessed validation field. Reports contain `errors` and `warnings`; use `--report report.json` to save one. The script implements only the JSON Schema keywords used by the bundled schema, plus structural checks for references, graph relationships, and dates. It is not a general-purpose JSON Schema engine.
