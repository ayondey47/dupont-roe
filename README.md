# DuPont ROE Decomposition

[![tests](https://github.com/ayondey47/dupont-roe/actions/workflows/tests.yml/badge.svg)](https://github.com/ayondey47/dupont-roe/actions/workflows/tests.yml)

**DuPont analysis** breaks **Return on Equity** into the levers that drive it —
profitability, asset efficiency, and leverage — so you can see *why* ROE is what
it is. Pure stdlib.

**3-factor:**
```
ROE = net profit margin × asset turnover × equity multiplier
    = (NI/Sales) × (Sales/Assets) × (Assets/Equity)
```

**5-factor** (splits the margin into tax, interest, and operating effects):
```
ROE = tax burden × interest burden × operating margin × asset turnover × equity multiplier
    = (NI/EBT) × (EBT/EBIT) × (EBIT/Sales) × (Sales/Assets) × (Assets/Equity)
```

## Use it

```bash
python cli.py --demo
python cli.py --three --ni 200 --sales 2000 --assets 4000 --equity 1000
python cli.py --five --ni 200 --ebt 280 --ebit 350 --sales 2000 --assets 4000 --equity 1000
```

```python
from dupont import three_factor, five_factor

d = three_factor(net_income=200, sales=2000, total_assets=4000, equity=1000)
print(d.net_profit_margin, d.asset_turnover, d.equity_multiplier, d.roe)  # 0.10 0.5 4.0 0.20

five_factor(net_income=200, ebt=280, ebit=350, sales=2000,
            total_assets=4000, equity=1000).roe
```

## Tests

```bash
pytest -q
```

Verify that both decompositions' products equal the direct ROE (NI/Equity), pin
each component, confirm 3- and 5-factor agree on the same inputs, and check that
more leverage raises ROE. Python 3.10 / 3.11 / 3.12. Stdlib only.

---

*Part of a corporate-finance / valuation portfolio by
[Ayon Dey](https://github.com/ayondey47). MIT licensed.*
