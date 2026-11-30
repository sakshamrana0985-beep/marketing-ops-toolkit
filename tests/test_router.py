"""The router exists to stop size deciding who gets called."""
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT); sys.path.insert(0, os.path.join(ROOT, "fit_router"))
from common import load            # noqa: E402
from router import score, best_fit, route  # noqa: E402

PRODUCTS = load("products")
BY_LINE = {p["product_line"]: p for p in PRODUCTS}

HUGE_MINER = {"account_id": "T1", "company": "Big Miner", "industry": "Mining",
              "employees": "40000", "city": "Ranchi", "region": "East",
              "description": "Open pit ore extraction and reserve planning",
              "annual_value_inr": "9000000"}
TINY_CHIP = {"account_id": "T2", "company": "Small Chips", "industry": "Semiconductors",
             "employees": "120", "city": "Pune", "region": "West",
             "description": "Mixed signal chip and pcb design",
             "annual_value_inr": "900000"}


def test_a_huge_mining_company_is_not_a_cad_lead():
    assert best_fit(HUGE_MINER, PRODUCTS)["product_line"] == "Mining Software"
    assert score(HUGE_MINER, BY_LINE["Mining Software"]) > score(HUGE_MINER, BY_LINE["CAD & PLM"])


def test_a_small_company_in_the_right_industry_still_wins():
    # the whole point: a 120 person chip firm beats a 40,000 person miner for EDA
    assert best_fit(TINY_CHIP, PRODUCTS)["product_line"] == "Electronic Design"
    assert score(TINY_CHIP, BY_LINE["Electronic Design"]) > score(HUGE_MINER, BY_LINE["Electronic Design"])


def test_size_alone_cannot_carry_a_wrong_industry():
    # size is worth 0.10, so it can never outrank an industry match on its own
    assert score(HUGE_MINER, BY_LINE["CAD & PLM"]) <= 0.40


def test_a_vague_company_goes_to_a_person_not_a_rep():
    vague = {"account_id": "T3", "company": "General Co", "industry": "Consulting",
             "employees": "140", "city": "Nagpur", "region": "West",
             "description": "General engineering consultancy", "annual_value_inr": "800000"}
    assert best_fit(vague, PRODUCTS)["needs_review"] is True


def test_every_routed_account_lands_in_exactly_one_place():
    accounts = load("accounts")
    regions, review = route(accounts, PRODUCTS)
    assert sum(len(rows) for rows in regions.values()) + len(review) == len(accounts)
