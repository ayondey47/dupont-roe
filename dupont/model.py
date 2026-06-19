"""DuPont ROE decomposition.

**3-factor:**

    ROE = net profit margin x asset turnover x equity multiplier
        = (NI / Sales) x (Sales / Assets) x (Assets / Equity)

**5-factor** (splits the margin into tax, interest, and operating effects):

    ROE = tax burden x interest burden x operating margin x asset turnover x equity multiplier
        = (NI/EBT) x (EBT/EBIT) x (EBIT/Sales) x (Sales/Assets) x (Assets/Equity)

In both cases the product equals ROE = NI / Equity; the decomposition just shows
which lever drives it (profitability, efficiency, or leverage).
"""
from __future__ import annotations

from dataclasses import dataclass


def _nz(value: float, what: str) -> float:
    if value == 0:
        raise ValueError(f"{what} must be non-zero")
    return value


@dataclass
class ThreeFactor:
    net_profit_margin: float
    asset_turnover: float
    equity_multiplier: float

    @property
    def roe(self) -> float:
        return self.net_profit_margin * self.asset_turnover * self.equity_multiplier


@dataclass
class FiveFactor:
    tax_burden: float
    interest_burden: float
    operating_margin: float
    asset_turnover: float
    equity_multiplier: float

    @property
    def roe(self) -> float:
        return (self.tax_burden * self.interest_burden * self.operating_margin
                * self.asset_turnover * self.equity_multiplier)


def three_factor(net_income: float, sales: float, total_assets: float,
                 equity: float) -> ThreeFactor:
    return ThreeFactor(
        net_profit_margin=net_income / _nz(sales, "sales"),
        asset_turnover=sales / _nz(total_assets, "total_assets"),
        equity_multiplier=total_assets / _nz(equity, "equity"),
    )


def five_factor(net_income: float, ebt: float, ebit: float, sales: float,
                total_assets: float, equity: float) -> FiveFactor:
    """5-factor DuPont. EBT = earnings before tax, EBIT = earnings before
    interest and tax."""
    return FiveFactor(
        tax_burden=net_income / _nz(ebt, "EBT"),
        interest_burden=ebt / _nz(ebit, "EBIT"),
        operating_margin=ebit / _nz(sales, "sales"),
        asset_turnover=sales / _nz(total_assets, "total_assets"),
        equity_multiplier=total_assets / _nz(equity, "equity"),
    )
