# Invariants

1. **A reader honoring `read(n)` is consumed only up to the size limit plus one probe byte.**
2. **Unsupported media fails with an explicit reason.**
3. **Incomplete timing data never counts as within budget.**
4. **Any recorded over-budget stage blocks display eligibility.**
5. **Metrics declare timing/drop/display fields, with no transcript or audio field.**
6. **Realtime usefulness is part of correctness.**

A perfect answer at the wrong time is still the wrong system behavior.
