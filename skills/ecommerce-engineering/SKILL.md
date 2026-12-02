---
name: ecommerce-engineering
description: Use for online stores, product catalogues, carts, checkout, orders, inventory, payments, shipping, promotions and admin workflows.
---
# E-commerce engineering
1. Map shopper, admin and operations journeys; identify region, currency, tax, shipping and payment constraints.
2. Model products, variants, prices, inventory, carts, orders, order items, payments, refunds and shipment states.
3. Treat prices, discounts, tax, stock and order totals as server-authoritative; snapshot item names/prices in order items.
4. Use idempotency for checkout/payment callbacks and handle retries, duplicate webhooks and partial failures.
5. Never store raw card data; use a compliant payment provider and verify webhook signatures.
6. Enforce ownership/roles on every order and admin endpoint; audit sensitive admin actions.
7. Design search/filter/sort, product detail, cart, checkout, confirmation, empty/error and out-of-stock states.
8. Test concurrency, overselling, price changes, abandoned checkout, refunds and inventory reconciliation.
## Deliver
Commerce domain model, checkout sequence, API contracts, security controls, state machine, test scenarios and operational checklist.
