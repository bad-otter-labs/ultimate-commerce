# ADR 0005 — Shared profitability calculations

**Proposed · 30 December 2026** · [Blueprint](../../BLUEPRINT.md#601-shared-profitability-calculations) · [Roadmap](../../ROADMAP.md#shared-profitability-calculations)

## Decision

Extend the shared engines in ADR 0002 and the ownership rules in
[ADR 0004](0004-supplier-fulfilment.md). Plan one read-only contribution
calculation in Pro analytics. Dropshipping, Creator Referrals and Customer
Photos can use it separately or together. None requires either sibling.
Free retains its public module and permission contracts and works on its
own. No new Free API, feature flag, storage, job or checkout behaviour.

## Common measure

Use one order currency and integer minor units. Retained revenue is
discounted ex-tax merchandise plus delivery charged, net of their respective
refunds. Deduct goods, fulfilment, payment and return costs, earned creator
commission and attributable programme costs, net of evidenced recoveries.
This is contribution before overhead. Divide by positive retained revenue
for contribution margin. Show losses and leave the percentage unavailable
at zero or negative revenue.

- WooCommerce owns orders, prices, discounts, delivery charged, tax and
  refunds. A customer refund does not prove a supplier credit. Paid voucher
  tender does not change merchandise revenue.
- Supplier and merchant parcel costs belong to their respective sources.
  Replace a quote with its invoice and count bundled postage once. Allocate
  shared costs deterministically and reconcile lines to the order.
- Creator Referrals owns earned commission after reversals. A payout settles
  that amount. Customer Photos distinguishes open reward exposure from a
  Woo discount already included on the order where it was used.
- Separate forecasts from actuals. Missing required evidence means incomplete,
  even after a module is disabled. Never combine currencies or treat unknown
  costs as zero. Limit cost access to authorised staff in scope.

## Acceptance and withdrawal

With £45 discounted merchandise and £4 delivery, £20 goods, £6 postage,
£1.50 fees and £4.50 commission leave £17 contribution. After a £10 item
refund with no supplier credit and commission revised to £3.50, £8 remains.
Replay must leave £8. A promised photo coupon changes exposure only.

Prove independence with every combination of the three modules. Verify
unchanged Woo totals, checkout, permissions and Free operation after Pro
removal. Use synthetic data and deny cross-business access. No new money
writer, balance, customer record or migration. Revert the proposal to
withdraw it without affecting orders or obligations.
