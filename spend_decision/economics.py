"""
Spend decision model: is this spend worth it, and what would change the answer.

Every spend argument I have been in turns on the same three numbers, and most
of them get had without any of the three on the table:

  1. What does one won customer cost us through this route?        (CAC)
  2. How long until we have earned that back?                      (payback)
  3. What is that customer worth over the time they stay?           (LTV)

One thing matters more here than in most places this model gets used. We
resell other companies' software, so a 42 lakh deal is not 42 lakh of ours.
Gross margin is roughly a quarter to a third. Every number below works on
gross profit, never on deal value, because deal value flatters everything and
decides nothing.
"""


def gross_profit_per_deal(avg_deal_inr, gross_margin_pct):
    """What we actually keep from one deal."""
    return avg_deal_inr * gross_margin_pct / 100.0


def cac(spend_inr, wins):
    """Cost to win one customer through this spend. Infinite if nothing won."""
    return spend_inr / wins if wins else float("inf")


def payback_months(cac_inr, gross_profit_inr, renewal_pct):
    """
    Months of gross profit needed to earn the acquisition cost back.

    Licences are annual, so the profit arrives in yearly lumps. Spreading it
    across twelve months is a simplification, and it flatters a deal that
    might not renew. Renewal rate is applied from year two onward.
    """
    if gross_profit_inr <= 0:
        return float("inf")
    year_one = gross_profit_inr / 12.0
    if cac_inr <= gross_profit_inr:
        return cac_inr / year_one
    # past the first year, only the share that renews keeps paying
    later = gross_profit_inr * renewal_pct / 100.0 / 12.0
    if later <= 0:
        return float("inf")
    return 12.0 + (cac_inr - gross_profit_inr) / later


def expected_years(annual_renewal_pct):
    """How long an average customer stays, from the renewal rate."""
    churn = 1.0 - annual_renewal_pct / 100.0
    return 1.0 / churn if churn > 0 else float("inf")


def ltv(avg_deal_inr, gross_margin_pct, annual_renewal_pct, cap_years=5):
    """
    Lifetime gross profit from one customer.

    Capped at five years on purpose. An 88% renewal rate implies an eight year
    customer, and no forecast I can defend reaches that far. The cap makes the
    number smaller and the argument stronger.
    """
    years = min(expected_years(annual_renewal_pct), cap_years)
    return gross_profit_per_deal(avg_deal_inr, gross_margin_pct) * years


def breakeven_wins(spend_inr, gross_profit_inr):
    """How many wins this spend needs just to pay for itself in year one."""
    if gross_profit_inr <= 0:
        return float("inf")
    return spend_inr / gross_profit_inr


MIN_WINS_TO_RANK = 3   # below this, the ratio is one deal's luck, not a trend


def assess(spend_inr, wins, avg_deal_inr, gross_margin_pct, annual_renewal_pct,
           min_ltv_to_cac=3.0, max_payback_months=18.0):
    """Return the numbers, the verdict, and the one thing that would flip it."""
    profit = gross_profit_per_deal(avg_deal_inr, gross_margin_pct)
    c = cac(spend_inr, wins)
    life = ltv(avg_deal_inr, gross_margin_pct, annual_renewal_pct)
    ratio = life / c if c else float("inf")
    pay = payback_months(c, profit, annual_renewal_pct)

    passes = ratio >= min_ltv_to_cac and pay <= max_payback_months

    return {
        "spend_inr": spend_inr,
        "wins": wins,
        # A channel with one win can show a spectacular ratio and mean nothing.
        # Divide by a small number and anything looks good. Saying so is the
        # difference between a number and an argument.
        "enough_data": wins >= MIN_WINS_TO_RANK,
        "gross_profit_per_deal_inr": profit,
        "cac_inr": c,
        "ltv_inr": life,
        "ltv_to_cac": ratio,
        "payback_months": pay,
        "verdict": "worth it" if passes else "not at these numbers",
        # the flip number: wins needed to clear the ratio bar at this spend
        "wins_needed": spend_inr / (life / min_ltv_to_cac) if life else float("inf"),
        "breakeven_wins": breakeven_wins(spend_inr, profit),
    }
