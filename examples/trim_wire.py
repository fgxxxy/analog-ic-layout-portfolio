"""Compute the removable ends of a wire in a synthetic one-dimensional example."""

from dataclasses import dataclass
from math import isfinite
from typing import Iterable


@dataclass(frozen=True)
class Interval:
    start: float
    end: float

    def __post_init__(self) -> None:
        if not (isfinite(self.start) and isfinite(self.end) and self.start < self.end):
            raise ValueError("An interval requires finite, strictly ordered bounds.")

    @property
    def length(self) -> float:
        return self.end - self.start


def trim_wire(wire: Interval, protected: Iterable[Interval], margin: float) -> Interval:
    """Keep the contact span and a caller-supplied margin in synthetic units."""
    contacts = tuple(protected)
    if not contacts:
        raise ValueError("At least one protected interval is required.")
    if not isfinite(margin) or margin < 0:
        raise ValueError("The margin must be finite and nonnegative.")

    left = min(contact.start for contact in contacts) - margin
    right = max(contact.end for contact in contacts) + margin
    if left < wire.start or right > wire.end:
        raise ValueError("The supplied wire cannot satisfy the requested retention margin.")
    return Interval(left, right)


if __name__ == "__main__":
    original = Interval(0, 42)
    contacts = (Interval(8, 10), Interval(24, 27))
    retained = trim_wire(original, contacts, margin=2)
    print(f"Before: {original.length:g} units, after: {retained.length:g} units")
    print(f"Removed: {original.length - retained.length:g} units")
