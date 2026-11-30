"""The matcher has to join shortened names and refuse to guess."""
import sys, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "leadlens"))
from match import resolve, coverage  # noqa: E402

NAMES = ["Nirvana Aerospace Systems", "Kaveri Motors", "Meghna Infra Projects",
         "Tapti Industrial Machinery", "Godavari Steel"]


def test_shortened_words_still_match():
    assert resolve("Nirvana Aerospace Sys.", NAMES)[0] == "Nirvana Aerospace Systems"
    assert resolve("Tapti Industrial Mach.", NAMES)[0] == "Tapti Industrial Machinery"


def test_legal_suffix_and_case_are_ignored():
    assert resolve("KAVERI MOTORS", NAMES)[0] == "Kaveri Motors"
    assert resolve("Godavari Steel Ltd", NAMES)[0] == "Godavari Steel"


def test_missing_trailing_words_still_match():
    assert resolve("Meghna Infra", NAMES)[0] == "Meghna Infra Projects"


def test_a_company_we_do_not_hold_is_left_alone():
    # the point of returning None: an unmatched row is better than a wrong merge
    assert resolve("Brahmaputra Cement", NAMES)[0] is None


def test_two_similar_accounts_are_not_guessed_between():
    pair = ["Shakti Motors North", "Shakti Motors South"]
    assert resolve("Shakti Motors", pair)[0] is None


def test_single_letter_is_not_treated_as_an_abbreviation():
    assert coverage("K Motors", "Kaveri Motors") < 1.0
