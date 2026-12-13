import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from compound_growth import compound_growth


def test_no_growth_no_contribution():
    rows = compound_growth(start=1000, monthly=0, annual_return_pct=0, years=5)
    assert rows[-1]["balance"] == 1000
    assert rows[-1]["growth"] == 0


def test_contributions_add_up():
    rows = compound_growth(start=0, monthly=100, annual_return_pct=0, years=1)
    assert rows[-1]["contributed"] == 1200
    assert rows[-1]["balance"] == 1200


def test_growth_is_positive():
    rows = compound_growth(start=10000, monthly=500, annual_return_pct=8, years=20)
    assert rows[-1]["balance"] > rows[-1]["contributed"]
    assert rows[-1]["growth"] > 0


def test_rejects_negative_amounts():
    try:
        compound_growth(start=-1, monthly=0, annual_return_pct=8, years=1)
        assert False, "expected ValueError"
    except ValueError:
        pass
