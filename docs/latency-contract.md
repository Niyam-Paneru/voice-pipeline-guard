# Realtime latency contract

The public gate treats timing as part of result validity.

| Stage state | Verdict |
|---|---|
| no stages recorded | incomplete |
| any recorded stage has no completion time | incomplete |
| timestamp or budget is malformed, non-finite or too large to represent, or elapsed time or budget is negative or non-finite | incomplete |
| all evidence is complete and any recorded stage exceeds its budget | exceeded budget |
| all recorded stages complete inside budget | within budget |

Only the final state is displayable.

Elapsed time keeps its fractional milliseconds. A 1,000.4 ms stage exceeds a 1,000 ms budget; equality at 1,000 ms passes. `report()` returns `(name, elapsed_ms, budget_ms, within_budget)` for each stage and never marks missing evidence as passing.

The caller must record every required stage, including stages that have started but not completed. The gate has no expected-stage registry and cannot detect a stage that was never recorded. Timestamps must be comparable numeric milliseconds, normally from one monotonic clock. Use nonnegative milliseconds for budgets. Supply integers or floats for all timing fields. Booleans and numeric strings yield an incomplete verdict. The gate compares durations before any display rounding.

These are per-stage checks. To check a total-turn deadline, record that interval as a stage too. A passing verdict does not itself send an answer, and a failing verdict does not cancel processing; the application must honor `displayable`.

This does not claim one universal latency budget for every voice product. It demonstrates the rule that a product-defined budget must be explicit and fail closed when recorded timing evidence is missing.
