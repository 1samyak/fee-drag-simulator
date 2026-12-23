"""Trace how explicit periodic percentage and fixed fees change a hypothetical wealth path."""
import argparse
import json
import math
import sys
from datetime import date
from decimal import Decimal, InvalidOperation

def num(x):
    if isinstance(x, bool) or x is None:
        raise ValueError("expected a finite number")
    try:
        d = Decimal(str(x))
    except (InvalidOperation, ValueError):
        raise ValueError(f"invalid number: {x!r}") from None
    if not d.is_finite():
        raise ValueError("expected a finite number")
    return d

def iso(s):
    if not isinstance(s, str):
        raise ValueError("expected ISO calendar date (YYYY-MM-DD)")
    d = date.fromisoformat(s)
    if d.isoformat() != s:
        raise ValueError("expected ISO calendar date (YYYY-MM-DD)")
    return d

def unique_keys(mapping):
    out = {}
    for k, v in mapping:
        if k in out:
            raise ValueError(f"duplicate JSON key: {k}")
        out[k] = v
    return out

def analyze(data):
    start=num(data["initial_value"])
    if start<=0:raise ValueError("initial value must be positive")
    periods=data["periods"]
    if not periods:raise ValueError("at least one period required")
    gross=net=start; all_fees=Decimal(0); rows=[]
    for i,p in enumerate(periods,1):
        r=num(p["gross_return"]); fee=num(p.get("fee_rate",0));fixed=num(p.get("fixed_fee",0))
        if r<-1 or not 0<=fee<=1 or fixed<0:raise ValueError("return >= -1; fee_rate in [0,1]; nonnegative fixed_fee required")
        gross*=1+r
        net_before_fee=net*(1+r)
        pct=net_before_fee*fee
        charged=pct+fixed
        if charged>net_before_fee:raise ValueError(f"period {i}: fees exceed remaining wealth; no negative-balance assumption")
        net=net_before_fee-charged;all_fees+=charged
        rows.append({"period":i,"gross_return":r,"gross_value":gross,
                     "net_before_fee":net_before_fee,"percentage_fee":pct,"fixed_fee":fixed,
                     "net_value":net,"cumulative_fee_paid":all_fees,
                     "cumulative_wealth_gap":gross-net})
    return {"periods":rows,"final_gross":gross,"final_net":net,"fees_paid":all_fees,
            "wealth_gap":gross-net,"gross_return":gross/start-1,"net_return":net/start-1,
            "foregone_growth_difference":gross-net-all_fees}

def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__.strip())
    p.add_argument("input", help="JSON path, or - for stdin")
    args = p.parse_args(argv)
    try:
        if args.input == "-":
            data = json.load(sys.stdin, object_pairs_hook=unique_keys)
        else:
            with open(args.input, encoding="utf-8") as f:
                data = json.load(f, object_pairs_hook=unique_keys)
        result = analyze(data)
        print(json.dumps(result, indent=2, sort_keys=True, default=str, allow_nan=False))
        return 0
    except (ValueError, KeyError, TypeError, AttributeError, IndexError, ArithmeticError, OSError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    raise SystemExit(main())
