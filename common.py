"""Shared helpers. Every tool reads the same synthetic CSVs in data/."""
import csv, os

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def load(name):
    """Read data/<name>.csv into a list of dicts."""
    with open(os.path.join(DATA, name + ".csv"), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def split(value):
    """Turn a comma separated cell into a clean list."""
    return [part.strip() for part in value.split(",") if part.strip()]


def rupees(amount):
    """Format a number the way an Indian budget sheet does: 1,85,000."""
    amount = int(round(amount))
    sign = "-" if amount < 0 else ""
    digits = str(abs(amount))
    if len(digits) <= 3:
        return sign + "Rs " + digits
    head, tail = digits[:-3], digits[-3:]
    groups = []
    while len(head) > 2:
        groups.insert(0, head[-2:])
        head = head[:-2]
    if head:
        groups.insert(0, head)
    return sign + "Rs " + ",".join(groups) + "," + tail
