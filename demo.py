"""Educational model of Figure 2(c), not a full regex compiler."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from typing import Iterable

def increment(values: Iterable[int]) -> frozenset[int]:
    return frozenset(n + 1 for n in values)

def counts(values: Iterable[int]) -> frozenset[int]:
    s = frozenset(values)
    if any(type(n) is not int or n < 0 for n in s):
        raise ValueError("counts must be nonnegative integers")
    return s

@dataclass(frozen=True)
class Ordinary:
    r: frozenset[int]
    s: frozenset[int]

@dataclass(frozen=True)
class Shared:
    physical: frozenset[int]
    r_pending: bool = True

    @property
    def r_view(self) -> frozenset[int]:
        # Only inspect this when explaining the representation, not in run_shared.
        return increment(self.physical) if self.r_pending else self.physical

def ordinary_after_a(initial: Iterable[int]) -> Ordinary:
    s = counts(initial)
    return Ordinary(increment(s), s)

def shared_after_a(initial: Iterable[int]) -> Shared:
    return Shared(counts(initial))

def run_ordinary(initial: Iterable[int]) -> frozenset[int]:
    branch = ordinary_after_a(initial)
    return branch.r | increment(branch.s)

def run_shared(initial: Iterable[int]) -> frozenset[int]:
    branch = shared_after_a(initial)
    # On b, s catches up with r's pending increment.
    # Increment once instead of incrementing separately and then taking a union.
    return increment(branch.physical)

def block_match(text: str, alternatives: Iterable[str], lo: int, hi: int) -> bool:
    """Exact membership for a finite set of equal-width literal blocks, repeated."""
    blocks = frozenset(alternatives)
    if not blocks or "" in blocks or len({len(s) for s in blocks}) != 1:
        raise ValueError("use nonempty blocks, all of the same width")
    if not 0 <= lo <= hi:
        raise ValueError("bounds must satisfy 0 <= min <= max")
    width = len(next(iter(blocks)))
    n, remainder = divmod(len(text), width)
    return not remainder and lo <= n <= hi and all(
        text[i:i + width] in blocks for i in range(0, len(text), width)
    )

def show(values: Iterable[int]) -> str:
    return "{" + ", ".join(map(str, sorted(values))) + "}"

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="mode", required=True)
    trace = modes.add_parser("trace", help="compare both Figure 2(c) traces")
    trace.add_argument("counts", type=int, nargs="*")
    match = modes.add_parser("match", help="match repeated equal-width literal blocks")
    match.add_argument("text")
    match.add_argument("--block", action="append", required=True)
    match.add_argument("--min", type=int, required=True)
    match.add_argument("--max", type=int, required=True)
    args = parser.parse_args()
    try:
        if args.mode == "match":
            print("ACCEPT" if block_match(args.text, args.block, args.min, args.max) else "REJECT")
            return
        original = ordinary_after_a(args.counts)
        shared = shared_after_a(args.counts)
        print(f"q (start): {show(args.counts)}")
        print(f"after a / ordinary: r = {show(original.r)}, s = {show(original.s)}")
        print(f"after a / shared: physical = {show(shared.physical)}, r owes +1")
        base, optimized = run_ordinary(args.counts), run_shared(args.counts)
        print(f"after b / ordinary: q = {show(base)}")
        print(f"after b / shared: q = {show(optimized)} (marker cleared)")
        print(f"same final set: {base == optimized}")
    except ValueError as e:
        parser.error(str(e))

if __name__ == "__main__":
    main()

