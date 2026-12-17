"""Stovall Coefficient: transparent cell-level calculation, not an empirical model.

Inputs are disjoint adult population cells with already-estimated joint probabilities.
No demographic, identity, or attraction probabilities are inferred by this program.
"""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from datetime import date
from math import isfinite
from typing import Iterable


def _validate_age_range(lo: int, hi: int) -> None:
    if not isinstance(lo, int) or not isinstance(hi, int) or not 18 <= lo <= hi:
        raise ValueError("Age bounds must be whole years with 18 <= minimum <= maximum")


@dataclass(frozen=True)
class Cell:
    cell_id: str
    age_min: int
    age_max: int
    count: float
    p_mutual: float
    p_encounter_given_mutual: float

    def validate(self) -> None:
        if not isinstance(self.cell_id, str) or not self.cell_id.strip():
            raise ValueError("cell_id must be a nonblank string")
        _validate_age_range(self.age_min, self.age_max)
        if not isfinite(self.count) or self.count < 0:
            raise ValueError("count must be finite and nonnegative")
        for name in ("p_mutual", "p_encounter_given_mutual"):
            p = getattr(self, name)
            if not isfinite(p) or not 0 <= p <= 1:
                raise ValueError(f"{name} must be finite and within [0,1]")


@dataclass(frozen=True)
class Result:
    demographic: float
    receptive: float
    encounter_feasible: float
    cells_used: int

    @property
    def per_10000_eligible(self) -> float | None:
        """Return the opportunity rate, undefined for an empty eligible pool."""
        if self.demographic == 0:
            return None
        return (self.encounter_feasible / self.demographic) * 10_000


def age_on(birth_date: date, as_of: date) -> int:
    if birth_date > as_of:
        raise ValueError("Birth date cannot be in the future")
    return as_of.year - birth_date.year - ((as_of.month, as_of.day) < (birth_date.month, birth_date.day))


def calculate(cells: Iterable[Cell], age_filter: tuple[int, int] | None = None) -> Result:
    """Compute D/R/O; cells crossing filter boundaries must be split upstream.

    Exclude the reference person and count each other adult once across cells.
    Supply probabilities for at least one opportunity over the same time window.
    The calculator cannot infer those probabilities or detect overlapping people.
    """
    if age_filter is not None:
        lo, hi = age_filter
        _validate_age_range(lo, hi)
    seen: set[str] = set()
    d = r = o = 0.0
    n = 0
    for c in cells:
        c.validate()
        if c.cell_id in seen:
            raise ValueError(f"Duplicate cell ID: {c.cell_id}")
        seen.add(c.cell_id)
        if age_filter is not None:
            if c.age_max < lo or c.age_min > hi:
                continue
            if c.age_min < lo or c.age_max > hi:
                raise ValueError(f"Cell {c.cell_id} straddles filter; split using observed age counts")
        d += c.count
        r += c.count * c.p_mutual
        o += c.count * c.p_mutual * c.p_encounter_given_mutual
        n += 1
    if not isfinite(d):
        raise ValueError("Total eligible population must be finite")
    if not 0 <= o <= r <= d:
        raise AssertionError("Population funnel invariants violated")
    return Result(d, r, o, n)


# Invented counts and probabilities for a 12-month example.
SYNTHETIC_CELLS = (
    Cell("synthetic_25_34", 25, 34, 1000, 0.10, 0.40),
    Cell("synthetic_35_44", 35, 44, 1200, 0.16, 0.50),
    Cell("synthetic_45_54", 45, 54, 900, 0.14, 0.45),
    Cell("synthetic_55_58", 55, 58, 400, 0.12, 0.35),
    Cell("synthetic_59_65", 59, 65, 700, 0.11, 0.40),
)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--example", action="store_true", help="run fabricated-data demonstration")
    args = parser.parse_args()
    if not args.example:
        parser.error("Only --example is supported; empirical estimation requires sourced inputs")
    age_filter = (25, 58)
    result = calculate(SYNTHETIC_CELLS, age_filter)
    rate = result.per_10000_eligible
    print("SYNTHETIC EXAMPLE ONLY - NOT SAN DIEGO DATA")
    print("Reference age: 42")
    print(f"Candidate ages at start: {age_filter[0]}-{age_filter[1]}")
    print("Time window: 12 months")
    print("Eligible adults (D):", f"{result.demographic:,.0f}")
    print("Expected mutually receptive (R):", f"{result.receptive:,.2f}")
    print("Stovall Coefficient (SC = O):", f"{result.encounter_feasible:,.2f}")
    print("Opportunities per 10,000 eligible:", f"{rate:,.2f}" if rate is not None else "N/A")


if __name__ == "__main__":
    main()
