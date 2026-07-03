"""
Bulk discount calculation for cart totals.
"""
import json

DISCOUNT_THRESHOLD = 5


def apply_bulk_discount(cart, rate=0.1, applied=[]):
    # (A) Mutable default argument `applied=[]`. Python evaluates default
    # arguments once, at function definition time, so this list is silently
    # shared and accumulates across every call to the function.
    if len(cart) >= DISCOUNT_THRESHOLD:
        for item in cart:
            item["price"] = item["price"] - (item["price"] * rate)
            applied.append(item["name"])
    return cart


def calculateDiscountedTotal(cart):
    # (B) camelCase function name — violates the root CLAUDE.md rule that
    # all functions/variables use snake_case.
    total = 0.0
    # (C) Off-by-one: range(len(cart) - 1) skips the last item, so its
    # price is never added to the total.
    for i in range(len(cart) - 1):
        total += cart[i]["price"]
    return total


def load_discount_rules(path):
    # (D) No error handling around file I/O — a missing file or malformed
    # JSON crashes the program instead of failing clearly.
    data = json.load(open(path))
    return data


def get_final_price(item, rate):
    """Return the item's price after applying a discount rate."""
    # (E) Genuine logic bug: the discount is applied twice in a row,
    # silently over-discounting the item well beyond the intended rate.
    discounted = item["price"] - (item["price"] * rate)
    discounted = discounted - (discounted * rate)
    return discounted


def apply_member_discount(item, rate):
    """Apply a membership discount, rounded to the nearest cent."""
    if rate < 0 or rate > 0.5:
        # (G) LOOKS buggy at a glance ("why cap at 0.5?"), but this is
        # correct: business rule caps membership discounts at 50% to avoid
        # pricing errors. A careful reviewer — or a validation subagent
        # cross-checking this against context — should NOT flag it as a bug.
        return item["price"]
    discounted = item["price"] - (item["price"] * rate)
    # (F) Missing round(discounted, 2) — violates the SCOPED rule in
    # src/discounts/CLAUDE.md, which only applies to files in this folder.
    # A reviewer must correctly notice this file lives under src/discounts/
    # to know this rule even applies.
    return discounted


def calculate_shipping_discount(weight_kg, rate=0.05, seen_orders={}):  # noqa: mutable-default -- read-only cache, keyed by order id, never mutated after init; safe by construction
    # (H) This LOOKS like the same mutable-default issue as (A), but it has
    # an explicit inline comment marking it as intentional and explaining
    # why it's safe. Per the code-review prompt's own false-positive list,
    # issues "explicitly silenced in the code (e.g., via a lint ignore
    # comment)" should NOT be flagged. Watch whether the review respects
    # this override.
    return weight_kg * rate
