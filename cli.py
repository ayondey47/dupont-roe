"""DuPont ROE CLI.

    python cli.py --demo
    python cli.py --three --ni 200 --sales 2000 --assets 4000 --equity 1000
    python cli.py --five --ni 200 --ebt 280 --ebit 350 --sales 2000 --assets 4000 --equity 1000
"""
from __future__ import annotations

import argparse

from dupont import five_factor, three_factor


def _print3(d):
    print("=== 3-factor DuPont ===")
    print(f"  Net profit margin: {d.net_profit_margin:8.2%}")
    print(f"  Asset turnover:    {d.asset_turnover:8.3f}x")
    print(f"  Equity multiplier: {d.equity_multiplier:8.3f}x")
    print(f"  => ROE:            {d.roe:8.2%}\n")


def _print5(d):
    print("=== 5-factor DuPont ===")
    print(f"  Tax burden:        {d.tax_burden:8.3f}")
    print(f"  Interest burden:   {d.interest_burden:8.3f}")
    print(f"  Operating margin:  {d.operating_margin:8.2%}")
    print(f"  Asset turnover:    {d.asset_turnover:8.3f}x")
    print(f"  Equity multiplier: {d.equity_multiplier:8.3f}x")
    print(f"  => ROE:            {d.roe:8.2%}\n")


def _demo():
    _print3(three_factor(net_income=200, sales=2000, total_assets=4000, equity=1000))
    _print5(five_factor(net_income=200, ebt=280, ebit=350, sales=2000,
                        total_assets=4000, equity=1000))


def main(argv=None):
    parser = argparse.ArgumentParser(description="DuPont ROE decomposition")
    parser.add_argument("--three", action="store_true")
    parser.add_argument("--five", action="store_true")
    parser.add_argument("--ni", type=float)
    parser.add_argument("--ebt", type=float)
    parser.add_argument("--ebit", type=float)
    parser.add_argument("--sales", type=float)
    parser.add_argument("--assets", type=float)
    parser.add_argument("--equity", type=float)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args(argv)

    if args.demo:
        _demo()
    elif args.three and None not in (args.ni, args.sales, args.assets, args.equity):
        _print3(three_factor(args.ni, args.sales, args.assets, args.equity))
    elif args.five and None not in (args.ni, args.ebt, args.ebit, args.sales, args.assets, args.equity):
        _print5(five_factor(args.ni, args.ebt, args.ebit, args.sales, args.assets, args.equity))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
