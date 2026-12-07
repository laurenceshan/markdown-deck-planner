# Markdown Deck Planner

Turn a Markdown document into a reviewed, traceable presentation plan before handing it to a slide renderer.

The agent recommends a slide count from the material, presents a slide-by-slide outline, incorporates feedback, and generates the detailed plan **only after the user confirms both the count and structure**. There is no fixed default slide range.

```mermaid
flowchart LR
    A[Markdown source] --> B[Content and complexity analysis]
    B --> C[Recommended count and outline]
    C --> D{User feedback}
    D -->|Revise| C
    D -->|Confirm| E[deck-plan.json]
    E --> F[Validation]
    F --> G[deck-plan.md review]
    F --> H[Presentation renderer]
```

## What it produces

- `outline-proposal.md`: proposed count, role breakdown, rationale, and a slide-by-slide table for confirmation.
- `deck-plan.json`: the authoritative content contract, created after confirmation.
- `deck-plan.md`: a readable review derived from the JSON, with sources, claim classifications, visual semantics, and open questions.

Each slide can describe an architecture diagram, process/flowchart, timeline, Gantt chart, comparison, or metric exhibit. The plan specifies meaning and relationships; the downstream renderer chooses coordinates, typography, colors, and branding.

## Before and after

The same fictional [sample Markdown](assets/example-input.md) runs through this showcase, from a prose brief to a traceable plan and a visual preview in a [general business template](assets/showcase/general-template.css).

**Before: the Markdown brief.** Scope, service interactions, acceptance targets, and dates start as prose.

![Before: the fictional order collaboration pilot Markdown source, with numbered lines.](assets/showcase/before.png)

**Skill output: the presentation plan.** The [example outline](assets/example-outline.md) recommends one cover and seven content slides. The [JSON plan](assets/example-deck-plan.json) and [readable review](assets/example-deck-plan.md) demonstrate the detailed output format, including sources and visual semantics. Eight slides is specific to this example.

![Example plan overview: eight slides with titles, visual types, and source references.](assets/showcase/plan.png)

**After, with a template: a visual reading preview.** A separate HTML adapter applies a neutral navy-and-teal template to the existing plan, showing architecture, a branching process, a comparison, a target metric, a timeline, and a Gantt chart.

![After: eight slides rendered in a general business template, preserving the approval rework loop, target qualification, and implementation dates.](assets/showcase/after.png)

The skill produces the plan; the slide images illustrate downstream rendering. These fictional fixtures do not record real user approval. In actual use, confirm both the proposed count and outline before generating the detailed plan.

Open the [local HTML preview](assets/showcase/index.html) or follow the [showcase regeneration instructions](assets/showcase/README.md) to reproduce the screenshots. No external images, fonts, or services are required by the preview.

## Requirements

- An agent that can read `SKILL.md`, interpret Markdown, ask the user for feedback, and write local files.
- Python 3.10+ for the validation and review helpers. They use only the standard library; no `pip install` step is needed.
- A separate presentation artifact, agent, or renderer to produce the actual slides.

The helpers do not call a model or summarize Markdown on their own. This repository is an agent skill, not a standalone document-to-PPT application.

## Install and invoke

Copy this repository's contents into a skill directory named `markdown-deck-planner` in your agent's personal skills location. For Codex, a typical destination is `~/.codex/skills/markdown-deck-planner`, or the equivalent `skills` directory under a configured `CODEX_HOME`. Keep `SKILL.md`, `references`, `scripts`, and `assets` together.

Example request:

```text
Use $markdown-deck-planner to read project-proposal.md.
The audience is business and technical leads. Use a business reading format.
Recommend a slide count and show a complete outline first.
Wait for my feedback and confirmation before generating deck-plan.json and deck-plan.md.
Do not invent missing dates, costs, or performance results.
```

The skill supports input in different languages. English package documentation does not force English output: the plan follows the source's primary language unless the user specifies another language.

## Confirmation workflow

1. Analyze independent points, source length, exhibit complexity, and reading mode.
2. Recommend a specific count, including covers, content, dividers, appendices, and any closing slide.
3. Show the title, purpose/key content, and visual type for every proposed slide.
4. Incorporate feedback and obtain confirmation of the current count and outline.
5. Generate the plan, set `page_policy.exact` to the confirmed count, validate it, and derive the review.

Reuse a clear confirmation already present in the conversation. An instruction such as "combine slides 2 and 3, keep the rest, and generate" authorizes that concrete revision; do not ask the same question again. A missing reply or a suggested count alone is not confirmation of an unseen outline.

Outline approval is separate from business approval. A confirmed outline may still produce a `draft` because prices, dates, staffing, or other business information remain unresolved.

See [Outline review](references/outline-review.md) for the complete feedback protocol and [the outline example](assets/example-outline.md) for the preview format. The examples are fictional demonstrations, not records of real user authorization.

## Try the included example

Run these commands from the repository root:

```sh
python scripts/validate_plan.py assets/example-deck-plan.json --source-root assets
python scripts/render_review.py assets/example-deck-plan.json --output example-review.md --source-root assets
python -m unittest discover -s tests -v
```

Inspect the [example input](assets/example-input.md), [outline](assets/example-outline.md), [JSON plan](assets/example-deck-plan.json), and [derived review](assets/example-deck-plan.md). The eight-slide example demonstrates all six visual types; eight is not a default or recommended count for other documents.

The validator prints `errors` and `warnings`. Exit codes are 0 for no errors (warnings allowed), 1 for contract/structural errors, and 2 for input/runtime failures. Use `--report report.json` to save a report.

## Contract and rendering

The current skill release is **1.2.0**. The output schema remains **1.0**.

| Field | Purpose |
|---|---|
| `deck` | Audience, objective, language, reading mode, and count policy. |
| `narrative` | Thesis, key claims, and ordered sections. |
| `slides` | Titles, copy, visual semantics, notes, and references. |
| `sources` | Relative file paths, line ranges, and exact excerpts. |
| `claims` | Facts, proposals, and assumptions with their sources/states. |
| `coverage` | Where registered source passages are used or why they are omitted. |
| `open_questions` | Unresolved information and affected slides. |

The [contract](references/contract.md), [schema](references/deck-plan.schema.json), and [visual types](references/visual-types.md) define the intermediate format. Use the [handoff prompt](references/handoff.md) when connecting a renderer. Confirm its actual support for the schema and editable diagrams; a JSON attachment alone does not establish compatibility.

Gantt plans preserve unknown dates as null, distinguish calendar/relative/unscheduled modes, and support finish-to-start dependencies. Dates use half-open intervals `[start,end)`. Unknown dates are not zero-length bars, and display order does not create dependencies. Architecture containment is separate from explicit communication edges.

## Review languages

The Markdown review has built-in English labels and optional Chinese labels in [assets/locales/zh.json](assets/locales/zh.json). The Chinese file is localization data retained for multilingual behavior; documentation and examples are in English.

For another language, translate every value in the renderer's `EN` label dictionary, keep its keys, save a labels JSON file, and pass `--labels path/to/labels.json`. The renderer never translates the plan's body content.

## Validation limits

The validator checks the bundled schema subset, IDs/references, containment and dependency cycles, date logic, hard counts, coverage, and optionally source excerpts. It rejects duplicate JSON keys and non-finite numbers. It is not a general-purpose JSON Schema engine.

Validation cannot establish that a claim is supported, a summary is complete, the user really confirmed an outline, or a slide will fit. Compare against the source and confirmation record, then render and inspect the final presentation. `ready` means the plan has no unresolved questions or pending claims and no structural errors; it does not imply externally verified facts, business approval, or a rendered deck.

## License

[MIT](LICENSE). The copyright notice uses "Markdown Deck Planner contributors."
