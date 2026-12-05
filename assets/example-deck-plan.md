# Order collaboration pilot (fictional example)

Status: **ready** | Version: 1.0 | Slides: 8

- Language: en-US
- Audience: Business and technical leads
- Objective: Confirm the pilot scope and implementation plan.
- Reading mode: business_reading
- Page policy (all roles included): {"target_min": 8, "target_max": 8, "exact": 8, "maximum": null}

Derived from JSON; edit JSON and regenerate this review. Visual specifications have not been rendered as PPT.

## Narrative and key points

Run a limited collaboration pilot covering order submission, approval, and status queries.

- [Source fact] Order and approval information currently reside in two systems and require manual handoffs. The pilot covers order submission, approval, and status queries only; payments and inventory changes are out of scope. (c2)
- [Source fact] The pilot acceptance target is 100% status-query coverage for in-scope orders. This is a target, not an achieved result. (c6)
- [Source fact] The product team owns requirements discovery from January 4 through January 8, 2027, inclusive. The architecture team owns system design from January 11 through January 15, inclusive; design starts after requirements discovery finishes. The solution review milestone is January 18, 2027. (c8)

## Sections

- Context and scope: s01, s02
- Solution and objectives: s03, s04, s05, s06
- Implementation plan: s07, s08

## Items to review

No unresolved questions.

## 01. Order collaboration pilot

- ID: s01; Role: cover; Section: overview
- Purpose: Project overview
- Title kind: topic; Evidence: None
- Layout hint: Renderer decides

This fictional internal order collaboration pilot is used only to demonstrate the presentation planning contract. Its audience is business and technical leads, and its objective is to confirm the pilot scope and implementation plan.

Evidence: c1

### Slide claims

- c1 [Source fact / Not applicable] This fictional internal order collaboration pilot is used only to demonstrate the presentation planning contract. Its audience is business and technical leads, and its objective is to confirm the pilot scope and implementation plan.; Source: src1

Source references: src1

### Speaker notes

- This slide uses fictional example material and must not be used as an actual project commitment.

## 02. Pilot scope and current state

- ID: s02; Role: content; Section: overview
- Purpose: Current state and scope
- Title kind: topic; Evidence: None
- Layout hint: Renderer decides

Order and approval information currently reside in two systems and require manual handoffs. The pilot covers order submission, approval, and status queries only; payments and inventory changes are out of scope.

Evidence: c2

### Slide claims

- c2 [Source fact / Not applicable] Order and approval information currently reside in two systems and require manual handoffs. The pilot covers order submission, approval, and status queries only; payments and inventory changes are out of scope.; Source: src2

Source references: src2

### Speaker notes

- This slide uses fictional example material and must not be used as an actual project commitment.

## 03. Order and approval service interactions

- ID: s03; Role: content; Section: solution
- Purpose: Solution architecture
- Title kind: topic; Evidence: None
- Layout hint: Renderer decides

### Visual semantics

```json
{
  "type": "architecture",
  "render_mode": "native_editable",
  "direction": "LR",
  "nodes": [
    {
      "id": "business",
      "label": "Business services",
      "kind": "container",
      "parent_id": null,
      "claim_ids": [
        "c3"
      ]
    },
    {
      "id": "orders",
      "label": "Order service",
      "kind": "component",
      "parent_id": "business",
      "claim_ids": [
        "c3"
      ]
    },
    {
      "id": "approval",
      "label": "Approval service",
      "kind": "component",
      "parent_id": "business",
      "claim_ids": [
        "c3"
      ]
    }
  ],
  "edges": [
    {
      "id": "request",
      "from": "orders",
      "to": "approval",
      "label": "Approval request",
      "relation": "control_flow",
      "claim_ids": [
        "c3"
      ]
    },
    {
      "id": "result",
      "from": "approval",
      "to": "orders",
      "label": "Approval result",
      "relation": "data_flow",
      "claim_ids": [
        "c3"
      ]
    }
  ]
}
```

### Slide claims

- c3 [Source fact / Not applicable] Business services include an order service and an approval service. The order service sends approval requests to the approval service, which returns approval results.; Source: src3

Source references: src3

### Speaker notes

- This slide uses fictional example material and must not be used as an actual project commitment.

## 04. Approval and rework process

- ID: s04; Role: content; Section: solution
- Purpose: Business process
- Title kind: topic; Evidence: None
- Layout hint: Renderer decides

### Visual semantics

```json
{
  "type": "process",
  "render_mode": "native_editable",
  "direction": "LR",
  "nodes": [
    {
      "id": "submit",
      "label": "Submit order",
      "kind": "start",
      "lane": "Operator",
      "claim_ids": [
        "c4"
      ]
    },
    {
      "id": "review",
      "label": "Approval",
      "kind": "decision",
      "lane": "Supervisor",
      "claim_ids": [
        "c4"
      ]
    },
    {
      "id": "deliver",
      "label": "Fulfillment",
      "kind": "end",
      "lane": null,
      "claim_ids": [
        "c4"
      ]
    },
    {
      "id": "revise",
      "label": "Revise order",
      "kind": "step",
      "lane": "Operator",
      "claim_ids": [
        "c4"
      ]
    }
  ],
  "edges": [
    {
      "id": "e1",
      "from": "submit",
      "to": "review",
      "label": null,
      "condition": null,
      "claim_ids": [
        "c4"
      ]
    },
    {
      "id": "e2",
      "from": "review",
      "to": "deliver",
      "label": null,
      "condition": "Approved",
      "claim_ids": [
        "c4"
      ]
    },
    {
      "id": "e3",
      "from": "review",
      "to": "revise",
      "label": null,
      "condition": "Rejected",
      "claim_ids": [
        "c4"
      ]
    },
    {
      "id": "e4",
      "from": "revise",
      "to": "review",
      "label": "Resubmit",
      "condition": null,
      "claim_ids": [
        "c4"
      ]
    }
  ]
}
```

### Slide claims

- c4 [Source fact / Not applicable] After an operator submits an order, a supervisor reviews it. Approved orders move to fulfillment; rejected orders are revised by the operator and resubmitted for approval.; Source: src4

Source references: src4

### Speaker notes

- This slide uses fictional example material and must not be used as an actual project commitment.

## 05. Current approach versus pilot

- ID: s05; Role: content; Section: solution
- Purpose: Option comparison
- Title kind: topic; Evidence: None
- Layout hint: Renderer decides

### Visual semantics

```json
{
  "type": "comparison",
  "render_mode": "native_editable",
  "columns": [
    {
      "id": "current",
      "label": "Current approach"
    },
    {
      "id": "pilot",
      "label": "Pilot approach"
    }
  ],
  "rows": [
    {
      "id": "transfer",
      "label": "Information handoff",
      "cells": [
        {
          "column_id": "current",
          "text": "Email handoff",
          "claim_ids": [
            "c5"
          ]
        },
        {
          "column_id": "pilot",
          "text": "System handoff",
          "claim_ids": [
            "c5"
          ]
        }
      ]
    },
    {
      "id": "query",
      "label": "Status queries",
      "cells": [
        {
          "column_id": "current",
          "text": "Manual inquiry",
          "claim_ids": [
            "c5"
          ]
        },
        {
          "column_id": "pilot",
          "text": "Unified queries",
          "claim_ids": [
            "c5"
          ]
        }
      ]
    }
  ]
}
```

### Slide claims

- c5 [Source fact / Not applicable] The current approach transfers information by email and requires manual status inquiries. The pilot transfers information through the system and provides unified status queries.; Source: src5

Source references: src5

### Speaker notes

- This slide uses fictional example material and must not be used as an actual project commitment.

## 06. Pilot acceptance target

- ID: s06; Role: content; Section: solution
- Purpose: Pilot target metric
- Title kind: topic; Evidence: None
- Layout hint: Renderer decides

### Visual semantics

```json
{
  "type": "metrics",
  "render_mode": "native_editable",
  "metrics": [
    {
      "id": "coverage",
      "label": "Order status-query coverage: acceptance target",
      "value": 100,
      "unit": "%",
      "period": "Pilot acceptance",
      "comparison": "Target only; no achieved result is available.",
      "claim_ids": [
        "c6"
      ]
    }
  ]
}
```

### Slide claims

- c6 [Source fact / Not applicable] The pilot acceptance target is 100% status-query coverage for in-scope orders. This is a target, not an achieved result.; Source: src6

Source references: src6

### Speaker notes

- This slide uses fictional example material and must not be used as an actual project commitment.

## 07. Project key events

- ID: s07; Role: content; Section: execution
- Purpose: Key events
- Title kind: topic; Evidence: None
- Layout hint: Renderer decides

### Visual semantics

```json
{
  "type": "timeline",
  "render_mode": "native_editable",
  "order_is_chronological": true,
  "events": [
    {
      "id": "requirements",
      "label": "Requirements discovery",
      "when": "January 2027",
      "description": null,
      "claim_ids": [
        "c7"
      ]
    },
    {
      "id": "pilot_review",
      "label": "Pilot review",
      "when": "February 2027",
      "description": null,
      "claim_ids": [
        "c7"
      ]
    }
  ]
}
```

### Slide claims

- c7 [Source fact / Not applicable] Requirements discovery is planned for January 2027, followed by a pilot review in February 2027.; Source: src7

Source references: src7

### Speaker notes

- This slide uses fictional example material and must not be used as an actual project commitment.

## 08. Implementation tasks and solution review

- ID: s08; Role: content; Section: execution
- Purpose: Implementation plan
- Title kind: topic; Evidence: None
- Layout hint: Renderer decides

### Visual semantics

```json
{
  "type": "gantt",
  "render_mode": "native_editable",
  "time_axis": {
    "mode": "calendar",
    "unit": "day",
    "origin": null
  },
  "tasks": [
    {
      "id": "t1",
      "name": "Requirements discovery",
      "start": "2027-01-04",
      "end": "2027-01-09",
      "owner": "Product team",
      "description": "Inclusive deadline: January 8; the exclusive end boundary is January 9.",
      "depends_on": [],
      "claim_ids": [
        "c8"
      ]
    },
    {
      "id": "t2",
      "name": "System design",
      "start": "2027-01-11",
      "end": "2027-01-16",
      "owner": "Architecture team",
      "description": "Inclusive deadline: January 15; the exclusive end boundary is January 16.",
      "depends_on": [
        {
          "task_id": "t1",
          "claim_ids": [
            "c8"
          ]
        }
      ],
      "claim_ids": [
        "c8"
      ]
    }
  ],
  "milestones": [
    {
      "id": "m1",
      "name": "Solution review",
      "at": "2027-01-18",
      "description": null,
      "claim_ids": [
        "c8"
      ]
    }
  ]
}
```

### Slide claims

- c8 [Source fact / Not applicable] The product team owns requirements discovery from January 4 through January 8, 2027, inclusive. The architecture team owns system design from January 11 through January 15, inclusive; design starts after requirements discovery finishes. The solution review milestone is January 18, 2027.; Source: src8

Source references: src8

### Speaker notes

- This slide uses fictional example material and must not be used as an actual project commitment.

## Source excerpts

### src1

example-input.md, lines 4–4

```text
This fictional internal order collaboration pilot is used only to demonstrate the presentation planning contract. Its audience is business and technical leads, and its objective is to confirm the pilot scope and implementation plan.
```

### src2

example-input.md, lines 7–7

```text
Order and approval information currently reside in two systems and require manual handoffs. The pilot covers order submission, approval, and status queries only; payments and inventory changes are out of scope.
```

### src3

example-input.md, lines 10–10

```text
Business services include an order service and an approval service. The order service sends approval requests to the approval service, which returns approval results.
```

### src4

example-input.md, lines 13–13

```text
After an operator submits an order, a supervisor reviews it. Approved orders move to fulfillment; rejected orders are revised by the operator and resubmitted for approval.
```

### src5

example-input.md, lines 16–16

```text
The current approach transfers information by email and requires manual status inquiries. The pilot transfers information through the system and provides unified status queries.
```

### src6

example-input.md, lines 19–19

```text
The pilot acceptance target is 100% status-query coverage for in-scope orders. This is a target, not an achieved result.
```

### src7

example-input.md, lines 22–22

```text
Requirements discovery is planned for January 2027, followed by a pilot review in February 2027.
```

### src8

example-input.md, lines 25–25

```text
The product team owns requirements discovery from January 4 through January 8, 2027, inclusive. The architecture team owns system design from January 11 through January 15, inclusive; design starts after requirements discovery finishes. The solution review milestone is January 18, 2027.
```

## Source coverage

- src1: used -> s01; Retain the topic scope, facts, and qualifications.
- src2: used -> s02; Retain the topic scope, facts, and qualifications.
- src3: used -> s03; Retain the topic scope, facts, and qualifications.
- src4: used -> s04; Retain the topic scope, facts, and qualifications.
- src5: used -> s05; Retain the topic scope, facts, and qualifications.
- src6: used -> s06; Retain the topic scope, facts, and qualifications.
- src7: used -> s07; Retain the topic scope, facts, and qualifications.
- src8: used -> s08; Retain the topic scope, facts, and qualifications.

## Claim ledger

- c1 [Source fact / Not applicable] This fictional internal order collaboration pilot is used only to demonstrate the presentation planning contract. Its audience is business and technical leads, and its objective is to confirm the pilot scope and implementation plan.; Source: src1; Note: None
- c2 [Source fact / Not applicable] Order and approval information currently reside in two systems and require manual handoffs. The pilot covers order submission, approval, and status queries only; payments and inventory changes are out of scope.; Source: src2; Note: None
- c3 [Source fact / Not applicable] Business services include an order service and an approval service. The order service sends approval requests to the approval service, which returns approval results.; Source: src3; Note: None
- c4 [Source fact / Not applicable] After an operator submits an order, a supervisor reviews it. Approved orders move to fulfillment; rejected orders are revised by the operator and resubmitted for approval.; Source: src4; Note: None
- c5 [Source fact / Not applicable] The current approach transfers information by email and requires manual status inquiries. The pilot transfers information through the system and provides unified status queries.; Source: src5; Note: None
- c6 [Source fact / Not applicable] The pilot acceptance target is 100% status-query coverage for in-scope orders. This is a target, not an achieved result.; Source: src6; Note: None
- c7 [Source fact / Not applicable] Requirements discovery is planned for January 2027, followed by a pilot review in February 2027.; Source: src7; Note: None
- c8 [Source fact / Not applicable] The product team owns requirements discovery from January 4 through January 8, 2027, inclusive. The architecture team owns system design from January 11 through January 15, inclusive; design starts after requirements discovery finishes. The solution review milestone is January 18, 2027.; Source: src8; Note: None
