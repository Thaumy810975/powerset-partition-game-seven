"""Check the numerical bounds and reproduce finite tests for MathOverflow 455120."""

from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import comb
from random import Random


def possible_points(family, selected):
    points = 0
    for member in family:
        if member & selected == 0:
            points |= member
    return points


def point_bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


def witness_family_check():
    q = 4
    for flags in range(1 << ((1 << q) - 1)):
        family = [member for member in range(1, 1 << q)
                  if flags & (1 << (member - 1))]
        if not family:
            continue
        seen = {0}
        for chosen in range(1 << q):
            if chosen in seen:
                seen.update(chosen | point for point in
                            point_bits(possible_points(family, chosen)))
        length = max(mask.bit_count() for mask in seen)
        shatter_size = max(mask.bit_count() for mask in range(1 << q)
                           if len({member & mask for member in family}) == 1 << mask.bit_count())
        if shatter_size + 1 > length:
            raise RuntimeError(("shattering witness", family))
        if len(family) > sum(comb(q, i) for i in range(length)):
            raise RuntimeError(("witness bound", family, length))
    print("PASS: all 32,768 witness families on four points")


def numerical_check():
    for n, group_cap in [(7, 13), (8, 29)]:
        highest_sizes = sorted((i.bit_count() for i in range(1, 1 << n)),
                               reverse=True)[:group_cap]
        total = sum(highest_sizes)
        low = 2 * ((1 << n) - 1) - 2 * group_cap - total
        if n == 7:
            # If all sizes are maximal, the top seven proper supports have size six.
            # Enumerate their one-deletion images and verify overlap.
            full = (1 << n) - 1
            large_supports = [full ^ point for point in point_bits(full)]
            deletions = [s ^ point for s in large_supports for point in point_bits(s)]
            if len(set(deletions)) >= len(deletions):
                raise RuntimeError("Expected a repeated one-deletion image")
            low += 1
        high = n * sum(comb(n - 1, i) for i in range(3))
        if low <= high:
            raise RuntimeError(("finite obstruction", n, low, high))
        print(f"PASS: n={n}, m<={group_cap}, lower W={low} > upper W={high}")


def direct_game(n, partition):
    blocks = defaultdict(list)
    for subset, label in enumerate(partition, start=1):
        blocks[label].append(subset)
    blocks = tuple(blocks.values())

    @lru_cache(maxsize=None)
    def explore(selected):
        active = [block for block in blocks if any(member & selected for member in block)]
        moves = possible_points([member for block in active for member in block], selected)
        if not moves:
            return len(active), selected.bit_count()
        continuations = [explore(selected | point) for point in point_bits(moves)]
        return tuple(map(max, zip(*continuations)))

    scores = [explore(point) for point in point_bits((1 << n) - 1)]
    score, length = map(max, zip(*scores))
    weight = 0
    for block in blocks:
        support = block_union(block)
        weight += sum((support ^ member).bit_count() for member in block)
    if 2 * score < len(blocks):
        raise RuntimeError(("half-block counterexample", n, partition))
    if length >= 2 and weight > n * sum(comb(n - 1, i) for i in range(length - 1)):
        raise RuntimeError(("play-length bound", n, partition, length, weight))


def block_union(block):
    support = 0
    for member in block:
        support |= member
    return support


def sample_games():
    random = Random(455120)
    for n in (6, 7):
        masks = range(1, 1 << n)
        for m, trial in product(range(9, 14), range(180)):
            raw = [random.randrange(m) for _ in masks]
            if trial % 2:
                # Blocks whose assigned members must share one low or high bit.
                offsets = random.sample(range(n), n)
                raw = [(next(i for i in offsets if s & (1 << i)) +
                        random.randrange(2) * n) % m for s in masks]
            # Empty labels are ignored by direct_game, as required by the problem.
            direct_game(n, raw)
        print(f"PASS: n={n}, 900 sampled partitions with exact legal-play search")


if __name__ == "__main__":
    witness_family_check()
    numerical_check()
    sample_games()
