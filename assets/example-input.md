# Order collaboration pilot: contract example

## Project overview
This fictional internal order collaboration pilot is used only to demonstrate the presentation planning contract. Its audience is business and technical leads, and its objective is to confirm the pilot scope and implementation plan.

## Current state and scope
Order and approval information currently reside in two systems and require manual handoffs. The pilot covers order submission, approval, and status queries only; payments and inventory changes are out of scope.

## Solution architecture
Business services include an order service and an approval service. The order service sends approval requests to the approval service, which returns approval results.

## Business process
After an operator submits an order, a supervisor reviews it. Approved orders move to fulfillment; rejected orders are revised by the operator and resubmitted for approval.

## Option comparison
The current approach transfers information by email and requires manual status inquiries. The pilot transfers information through the system and provides unified status queries.

## Pilot target metric
The pilot acceptance target is 100% status-query coverage for in-scope orders. This is a target, not an achieved result.

## Key events
Requirements discovery is planned for January 2027, followed by a pilot review in February 2027.

## Implementation plan
The product team owns requirements discovery from January 4 through January 8, 2027, inclusive. The architecture team owns system design from January 11 through January 15, inclusive; design starts after requirements discovery finishes. The solution review milestone is January 18, 2027.
