import pytest

from dupont import five_factor, three_factor


def test_three_factor_product_equals_roe():
    ni, sales, assets, equity = 200, 2000, 4000, 1000
    d = three_factor(ni, sales, assets, equity)
    assert d.roe == pytest.approx(ni / equity)          # 0.20


def test_three_factor_components():
    d = three_factor(net_income=200, sales=2000, total_assets=4000, equity=1000)
    assert d.net_profit_margin == pytest.approx(0.10)
    assert d.asset_turnover == pytest.approx(0.50)
    assert d.equity_multiplier == pytest.approx(4.0)


def test_five_factor_product_equals_roe():
    ni, ebt, ebit, sales, assets, equity = 200, 280, 350, 2000, 4000, 1000
    d = five_factor(ni, ebt, ebit, sales, assets, equity)
    assert d.roe == pytest.approx(ni / equity)


def test_five_factor_components():
    d = five_factor(net_income=200, ebt=280, ebit=350, sales=2000,
                    total_assets=4000, equity=1000)
    assert d.tax_burden == pytest.approx(200 / 280)
    assert d.interest_burden == pytest.approx(280 / 350)
    assert d.operating_margin == pytest.approx(350 / 2000)
    assert d.asset_turnover == pytest.approx(0.5)
    assert d.equity_multiplier == pytest.approx(4.0)


def test_three_and_five_factor_agree():
    args = dict(net_income=180, sales=2500, total_assets=5000, equity=1500)
    roe3 = three_factor(**args).roe
    roe5 = five_factor(net_income=180, ebt=250, ebit=320,
                       sales=2500, total_assets=5000, equity=1500).roe
    assert roe3 == pytest.approx(roe5)


def test_higher_leverage_raises_roe():
    low = three_factor(200, 2000, 4000, 2000).roe   # equity multiplier 2
    high = three_factor(200, 2000, 4000, 1000).roe  # equity multiplier 4
    assert high > low


def test_validation():
    with pytest.raises(ValueError):
        three_factor(200, 0, 4000, 1000)
    with pytest.raises(ValueError):
        three_factor(200, 2000, 4000, 0)
    with pytest.raises(ValueError):
        five_factor(200, 0, 350, 2000, 4000, 1000)
