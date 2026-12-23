# fee-drag-simulator

Trace how explicit periodic percentage and fixed fees change a hypothetical wealth path.

This zero-dependency Python tool is designed for analysts, data engineers, and developers working with explicit, local finance data. It makes no network calls, does not place orders, and is not investment, legal or tax advice.

## Quick start

Python 3.10+; no package installation required.

```sh
git clone https://github.com/1samyak/fee-drag-simulator.git
cd fee-drag-simulator
python fee_drag.py example.json
python -m unittest -v
```

Use `-` to read JSON from stdin. Successful output is JSON; malformed or unsupported input returns exit status 2 and a diagnostic to stderr. Decimal results are represented as strings to avoid float rounding.

## Input and output

```json
{
  "initial_value": "10000",
  "periods": [
    {
      "gross_return": ".07",
      "fee_rate": ".01",
      "fixed_fee": "10"
    },
    {
      "gross_return": ".07",
      "fee_rate": ".01",
      "fixed_fee": "10"
    },
    {
      "gross_return": "-.05",
      "fee_rate": ".01",
      "fixed_fee": "10"
    }
  ]
}
```

The included [example output](example-output.json) is generated from this synthetic fixture.

Each period applies the supplied gross return to both paths, then applies that period's percentage fee to the net path's post-return wealth, then subtracts the fixed fee. Decimal fractional rates, not percentage points. This convention is fully visible in each output row. No deposits, taxes, inflation, daily accrual or real fund fee schedule; use explicit period rates rather than passing annual rates to monthly periods unconverted. Total fees paid differs from the final wealth gap because foregone growth or losses can compound. The input is hypothetical and not a prediction of future investment returns.

## License

MIT. See [LICENSE](LICENSE).
