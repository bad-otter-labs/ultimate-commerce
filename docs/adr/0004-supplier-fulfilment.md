# ADR 0004 — Supplier fulfilment and merchant shipping

**Proposed · 30 December 2026**. The scope for implementation starts with
read-only diagnostics. This decision grants no release or provider access.

## Decision

Keep the Free and Pro split in ADR 0001 and the shared engines and stock
authority in ADRs 0002–0003. A supplier shipping a product to a customer
and a carrier transporting the merchant's parcel perform different jobs.
An order may involve both. Reimplementing a second checkout or forwarding
the full order to every connected system would create conflicting charges,
unnecessary disclosures and duplicate dispatches.

| Responsibility | Owner |
| --- | --- |
| Products, variations, sellable stock, cart, selected shipping rates, tax, order, payment and monetary refunds | WooCommerce and its configured integrations |
| Public extension points, cart and account presentation | Free |
| Supplier capability checks, variant mappings, operational allocation, approval, exceptions and reconciliation | Pro, shared with Hub |
| Service availability, supplier charges, acceptance and actual dispatch | The responsible supplier or merchant shipping provider |
| Allowed regions, lead-time limits, returns, costs and substitutions | Merchant configuration |

## Consequences

1. Start with an opt-in, local, privileged report. Absence of a signal
   cannot prove isolation. A webhook indicates a possible data path.
   It cannot certify a connection or a paid order. Keep commercial details
   out of support exports and avoid polling, provider calls and mutations.
2. Future routing allocates physical line quantities by supplier, origin
   and parcel. Each operation has one writer. Existing connectors can remain
   the writer. Suppress duplicate stock updates, charges, dispatches and
   notifications. Treat unknown ownership as a hold.
3. Use the responsible supplier's evidence for supplier-dispatched items
   and the merchant's chosen Woo shipping integration for merchant parcels.
   Keep supplier cost, customer price and actual postage distinct. Recheck
   after changes to quantities, destination, service, currency or expiry.
   A missing required quote blocks that purchase. A tracking outage alone
   does not. Reconfirm any changed total before payment.
4. Prove order isolation across webhooks, polling and manual exports,
   including unrelated orders. Require eligible paid items, restricted
   recipients, durable duplicate protection and reconciliation after
   uncertain responses. Refunds and supplier cancellation are independent.
   Test partial quantities and notification ownership before mixed orders.
5. Keep the read-only milestone reversible by disabling it. Later writes
   need separate lifecycle, privacy, retention, migration and rollback
   reviews. No new tables, checkout overrides or public APIs in D1.

See [blueprint §51.1](../../BLUEPRINT.md#511-dropshipping-and-supplier-fulfilment)
and the [master roadmap](../../ROADMAP.md).
