import sys
import heapq
from itertools import cycle, takewhile
from collections import Counter


CROPS = ['r', 'o', 'y', 'g', 'b', 'v']
RESHUFFLE_ORDER =  [CROPS[0]]+ CROPS[:0:-1]


def read_file(file_name: str) -> list[str]:
    with open(file_name) as f:
        return f.read().splitlines()


def run_program(program: str) -> int:
    steps = 0
    pos = 0
    for instruction in program:
        target = CROPS.index(instruction)
        steps += (target - pos - 1) % len(CROPS) + 1
        pos = target
    return steps


def run_reshuffled_program(program: str) -> int:
    counts = Counter(program)
    reshuffled = "".join(color * counts[color] for color in RESHUFFLE_ORDER)
    return run_program(reshuffled)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Please provide the input file!", file=sys.stderr)
        exit(-1)

    program = read_file(sys.argv[1])[0]

    print(f"Phase 1: {run_program(program)}")
    print(f"Phase 2: {run_reshuffled_program(program)}")

