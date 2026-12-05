# Six visual types

Use stable IDs and supporting claim IDs for nodes, relationships, tasks, metrics, and cells. The schema defines exact fields. Do not assign coordinates, fonts, colors, or brand assets.

## architecture

Nodes contain `id`, `label`, `kind`, `parent_id`, and `claim_ids`. Kinds are `container` and `component`. Nest layers, groups, and modules using containers; null parent means a top-level node. Edges contain `id`, `from`, `to`, `label`, `relation`, and `claim_ids`. Relations are `data_flow`, `control_flow`, `dependency`, or `association`.

Containment and adjacency do not establish communication. Create an edge only for an explicit source relationship or an explicitly labeled proposal. An empty edge array is valid. Do not add arrows for decoration or treat a UI dropdown indicator as an architecture arrow. Containment must be acyclic and parents must be containers. A container may express a system boundary; do not assume all arrows point the same way.

## process, including flowcharts

Node kinds are `start`, `end`, `step`, and `decision`; nullable `lane` identifies a responsibility lane. An edge's `condition` may be null. Preserve explicit branch conditions; record unknown ones as open questions. Presentation order alone does not establish business control flow.

Explicit business loops are valid: do not remove a rework branch merely because it creates a cycle. Known decision exits should have distinct conditions. Missing conditions remain null and trigger a warning rather than invented criteria.

## timeline

Events contain `id`, `label`, `when`, `description`, and `claim_ids`. `when` preserves the source's expression or is null, for example "Q1 2027" or "after project kickoff." Do not invent an exact date. Set `order_is_chronological=false` if chronology is unresolved. A timeline expresses events; it does not replace a schedule with durations and dependencies.

## gantt

`time_axis.mode` is `calendar`, `relative`, or `unscheduled`.

- Calendar: `unit=day`, `origin=null`. Task start/end are ISO `YYYY-MM-DD` strings or null. Use half-open intervals `[start,end)`: an inclusive January 9 deadline becomes an exclusive January 10 end, with the conversion explained in the description. Visible labels may show the inclusive deadline. Do not ignore this boundary conversion.
- Relative: unit is day or week and origin names an explicit anchor such as "project kickoff." Start/end are nonnegative offsets in that unit, also using `[start,end)`. When timing must be proposed, obtain the user's requested/confirmed scheduling assumptions first. Do not invent dependencies.
- Unscheduled: origin is null and all start/end values are null. Present tasks and known dependencies as an unscheduled plan. Keep the plan draft with a date-related open question; do not present it as a complete schedule.

Tasks include nullable owner, description, claims, and `depends_on`. Each dependency names a predecessor task and supporting claims. Version 1 expresses finish-to-start (FS) only. Preserve other relationship types in explanatory text and flag the adaptation need; do not disguise them as FS. When dates/offsets are available, a successor must start no earlier than the predecessor's end. Do not infer dependencies from list order. Dependency cycles and self-dependencies are errors.

Milestones use `at`, an ISO date, relative offset, or null. Normal tasks require end greater than start; use a milestone for zero duration. Do not claim resource leveling, critical-path analysis, or a precise project forecast.

## comparison

Columns have ID/label. Rows have ID/label/cells. Each cell references a column ID and carries text and claims. Every row must cover each column once. Keep scope, period, and units comparable. Use "to be confirmed" plus an open question for unknowns, not zero. Do not invent ratings or scores, or imply a statistical chart exists without backing data.

## metrics

Metrics contain `id`, `label`, `value`, `unit`, `period`, `comparison`, and `claim_ids`. Value is numeric or null; make units and periods explicit. Comparison is a supported short phrase or null. Preserve the difference between percentage growth and percentage points. A missing value requires an open question; never render it as zero or fabricate a metric.

## Previews and fallbacks

Optional `preview_mermaid` is omitted by default. If used, derive it from the same nodes and edges; disclose unverified syntax when relevant. A renderer should create editable shapes, connectors, tables, or data charts from the semantics. If it cannot support a structure, report the capability gap rather than silently dropping elements or substituting screenshots.
