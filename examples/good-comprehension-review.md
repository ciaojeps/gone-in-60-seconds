# Good Comprehension Review

## What changed

Checkout now rejects expired promotion codes inside `POST /api/checkout` before payment intent creation. Previously, expired-code handling only happened in the browser, so direct API callers could still submit stale codes.

## Where in the flow

The change runs after cart total calculation and before `createPaymentIntent` in the checkout request flow. It touches the server-side promo validation branch, not the catalog or cart-building flow.

## Risk

Valid promotion codes could be rejected if expiry timestamps are parsed in the wrong timezone. Existing carts with expired codes now fail earlier, so support may see a clearer checkout error instead of a later payment failure.

## Verification

Ran `npm test -- checkout` and manually posted one valid code, one expired code, and one unknown code to `/api/checkout`. Confirmed the valid code reaches payment intent creation and the expired code returns a 400 response before payment setup.

## Rollback

Revert the server-side promo validation commit. If the release is already live and checkout errors spike, temporarily disable promo-code entry in the UI while reverting the API change.
