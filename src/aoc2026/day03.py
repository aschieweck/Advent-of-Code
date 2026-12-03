import sys
import heapq
from itertools import cycle, takewhile
from collections import Counter


def read_file(file_name: str) -> list[str]:
    with open(file_name) as f:
        return f.read().splitlines()


def count_squares(forest: list[str]) -> int:
    squares = 0
    side_length = len(forest)
    for x in range(side_length):
        for y in range(side_length):
            for diff in range(1, side_length - max(x, y)):
                x2 = x + diff
                y2 = y + diff
                if forest[x][y] == forest[x2][y] == forest[x][y2] == forest[x2][y2] == "#":
                    squares += 1
    return squares


def count_squares_rotated(forest: list[str]) -> int:
    squares = 0
    side_length = len(forest)

    def is_tree(x: int, y: int) -> bool:
        return 0 <= x < side_length and 0 <= y < side_length and forest[x][y] == "#"

    for x in range(side_length):
        for y in range(side_length):
            for dx in range(1, side_length):
                for dy in range(side_length - dx):
                    if (
                        is_tree(x, y)
                        and is_tree(x + dx, y + dy)
                        and is_tree(x + dx - dy, y + dy + dx)
                        and is_tree(x - dy, y + dx)
                    ):
                        squares += 1
    return squares


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Please provide the input file!", file=sys.stderr)
        exit(-1)

    forest = read_file(sys.argv[1])

    print(f"Phase 1: {count_squares(forest)}")
    print(f"Phase 2: {count_squares_rotated(forest)}")

