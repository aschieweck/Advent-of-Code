import sys
import heapq
from math import prod
from collections import defaultdict


def read_file(file_name: str) -> list[str]:
    with open(file_name) as f:
        return f.read().splitlines()


def get_three_most_common(container_ids: list[int]) -> tuple[list[int], list[int]]:
    counts = defaultdict(int)
    for id_ in container_ids:
        counts[id_] += 1

    ranked = sorted(counts, key=counts.__getitem__, reverse=True)

    most = ranked[:3]
    least = ranked[:-4:-1]
    return most, least


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Please provide the input file!", file=sys.stderr)
        exit(-1)

    inputs_str = read_file(sys.argv[1])
    inputs = [int(x) for x in inputs_str]

    top3, least3 = get_three_most_common(inputs)

    print(f"Phase 1: {top3} -> {prod(top3)}")
    print(f"Phase 2: {least3} -> {prod(least3)}")
