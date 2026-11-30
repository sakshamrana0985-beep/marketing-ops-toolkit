"""
Company name matching.

The same company is written several ways across the sheets the data came
from: "Kaveri Motors Ltd", "KAVERI MOTORS", "Nirvana Aerospace Sys.". An
exact match finds a third of a customer's contacts and lets the rep assume
that is all there is.

Comparing the two strings as a whole does not work here, because the common
case is a name that was shortened: "Meghna Infra" against "Meghna Infra
Projects" looks only 73% similar as text, but it is obviously the same
company. So the comparison is per word, and a shortened word counts as a
match for the word it starts.

difflib is standard library, so this repo installs nothing to run. A heavier
matching library would score a little better and would not change any
decision this tool supports.
"""
import difflib
import re

# Legal suffixes only. Words like "Sys" or "Mach" look like noise but they
# are the abbreviation we are trying to resolve, so they must survive.
NOISE = {"ltd", "limited", "pvt", "private", "inc", "llp", "co", "corp",
         "corporation", "company", "and", "the"}

MIN_ABBREVIATION = 3   # "sys" may stand for "systems"; "s" may not
ACCEPT = 0.85          # share of the written words that must find a home
MARGIN = 0.15          # how far ahead of the runner up the winner must be


def normalise(name):
    """Lower case, drop punctuation, drop legal suffixes."""
    words = re.sub(r"[^a-z0-9 ]", " ", name.lower()).split()
    kept = [w for w in words if w not in NOISE]
    return kept or words


def word_matches(written_word, canonical_words):
    """True if this word appears in the canonical name, whole or shortened."""
    return any(written_word == word
               or (len(written_word) >= MIN_ABBREVIATION and word.startswith(written_word))
               for word in canonical_words)


def coverage(written, canonical):
    """What share of the written words are accounted for by the canonical name."""
    written_words = normalise(written)
    canonical_words = normalise(canonical)
    if not written_words:
        return 0.0
    hits = sum(1 for word in written_words if word_matches(word, canonical_words))
    return hits / len(written_words)


def similarity(a, b):
    """Whole string likeness, used only to separate two equal candidates."""
    return difflib.SequenceMatcher(None, " ".join(normalise(a)), " ".join(normalise(b))).ratio()


def resolve(written, canonical_names):
    """Map a company as written in a sheet to the name we hold it under.

    Returns (match, score). match is None when nothing clears the bar or when
    two accounts are too close to call. That is deliberate: a wrong merge
    hides one customer's contacts inside another's, which is worse than a row
    a person has to place by hand.
    """
    scored = sorted(((coverage(written, name), similarity(written, name), name)
                     for name in canonical_names), reverse=True)
    best_cover, best_sim, best_name = scored[0]

    if best_cover < ACCEPT:
        return None, round(best_cover, 3)

    if len(scored) > 1:
        runner_cover, runner_sim, _ = scored[1]
        # equally covered by two accounts: only the text itself can separate them
        if runner_cover == best_cover and (best_sim - runner_sim) < MARGIN:
            return None, round(best_cover, 3)

    return best_name, round(best_cover, 3)
