"""This model argues for real money, so the arithmetic is pinned down."""
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "spend_decision"))
from economics import (gross_profit_per_deal, cac, payback_months, ltv,  # noqa: E402
                   expected_years, breakeven_wins, assess, MIN_WINS_TO_RANK)


def test_margin_not_deal_value_is_what_we_keep():
    # the whole point: we resell, so a 40 lakh deal is not 40 lakh of ours
    assert gross_profit_per_deal(4000000, 25) == 1000000


def test_cac_is_spend_over_wins():
    assert cac(1000000, 4) == 250000


def test_no_wins_means_infinite_cost_not_a_crash():
    assert cac(500000, 0) == float("inf")
    r = assess(500000, 0, 4000000, 25, 85)
    assert r["verdict"] == "not at these numbers"


def test_payback_inside_the_first_year():
    # cac 500k against 1.2m a year of profit: 100k a month, so five months
    assert payback_months(500000, 1200000, 85) == 5.0


def test_payback_past_the_first_year_uses_the_renewal_rate():
    # 1.5m cac, 1.2m profit in year one leaves 300k, and only 80% renews
    # 1.2m * 0.8 / 12 = 80k a month, so 300k / 80k = 3.75 months on top of 12
    assert abs(payback_months(1500000, 1200000, 80) - 15.75) < 0.01


def test_a_customer_who_never_leaves_is_not_worth_infinity():
    # 95% renewal implies 20 years. 1 - 0.95 is not exactly 0.05 in binary
    # floating point, so compare within a tolerance rather than exactly.
    assert abs(expected_years(95) - 20.0) < 1e-9
    capped = ltv(1000000, 30, 95)
    assert capped == 300000 * 5


def test_breakeven_is_wins_needed_to_cover_the_spend():
    assert breakeven_wins(2000000, 500000) == 4.0


def test_one_win_is_never_enough_to_rank_on():
    # a single win can show a spectacular ratio and mean nothing
    r = assess(60000, 1, 3000000, 30, 82)
    assert r["ltv_to_cac"] > 50
    assert r["enough_data"] is False


def test_enough_wins_clears_the_sample_guard():
    assert assess(600000, MIN_WINS_TO_RANK, 3000000, 30, 82)["enough_data"] is True


def test_a_thin_margin_can_fail_a_deal_that_looks_big():
    # same spend, same wins, same headline deal: margin alone decides it
    fat = assess(5000000, 3, 4000000, 30, 85)
    thin = assess(5000000, 3, 4000000, 3, 85)
    assert fat["verdict"] == "worth it"
    assert thin["verdict"] == "not at these numbers"
