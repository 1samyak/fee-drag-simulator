# Fee Drag Simulator

Simulate two hypothetical wealth paths from the same gross return assumptions: one without fees, one with explicitly entered fees. Useful for testing how a reporting or calculator pipeline handles compounding and fixed charges.

```sh
python fee_drag.py example.json
```

The [three-period example](example.json) starts at 10,000, applies +7%, +7% and -5% gross returns, then charges 1% and 10 fixed units each period. The [output](example-output.json) shows approximately:

| Metric | Value |
|---|---:|
| Final gross wealth | 10,876.55 |
| Final net wealth | 10,524.14 |
| Total fees paid | 356.64 |
| Final wealth gap | 352.41 |

The last two values differ because paid fees would themselves have experienced subsequent gains or losses.

## Calculation order

For each supplied period:

1. Apply gross_return to both paths.
2. Apply fee_rate to the net path's post-return balance.
3. Subtract fixed_fee from that net balance.

Use fractions (0.01 means 1%) and period-consistent rates, not annual values unconverted in a monthly schedule. Positive initial value is required, returns must be at least -1, fee_rate between 0 and 1, fixed fees nonnegative. An input causing fees to exceed remaining wealth is rejected rather than modeled as negative balance.

The output contains every step and cumulative fee/wealth gap. Taxes, inflation, deposits, actual fund expense schedules, daily accrual and future predictions are not covered.

## Tests

Python 3.10+ only; JSON file or - (stdin) in, JSON out. Decimal outputs are strings. Input errors exit 2.

```sh
python -m unittest -v
```

Fixtures are synthetic. No network calls or order placement; not investment, legal or tax advice.

[MIT License](LICENSE).
