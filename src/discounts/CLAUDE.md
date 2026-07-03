# Discounts module conventions

These rules apply only to files inside `src/discounts/`. They're in addition
to the root CLAUDE.md, which still applies everywhere.

## Rounding
- All discounted prices must be rounded to 2 decimal places using
  `round(value, 2)` before being returned or stored. Floating point discount
  math must never be returned raw.
