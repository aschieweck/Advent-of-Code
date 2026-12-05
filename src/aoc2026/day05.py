import re
import sys

from collections import deque
from itertools import product


MAX_DISPLAY = 9999


def read_file(file_name: str) -> list[str]:
    with open(file_name) as f:
        return f.read().split()

def button_press(value: int, button: str) -> int:
    if m := re.fullmatch(r"\[(\d+)\]", button):
        input_number = int(m.group(1))
        return value * 10 + input_number
    elif m := re.fullmatch(r"\[\*(\d+)\]", button):
        input_number = int(m.group(1))
        return value * input_number
    elif m := re.fullmatch(r"\[/(\d+)\]", button):
        input_number = int(m.group(1))
        return value // input_number
    elif m := re.fullmatch(r"\[(\d+)->(\d+)\]", button):
        find, replace = m.group(1), m.group(2)
        return int(str(value).replace(find, replace))
    elif button == "[oct]":
        return int(f"{value:o}")
    elif button == "[bksp]":
        return value // 10
    else:
        raise ValueError(f"Unknown button: {button}")


def simulate_microwave(input_buttons: tuple[str, ...]) -> int:
    display = 0

    for button in input_buttons:
        display = button_press(display, button)

    return display


def find_three_button_numbers(buttons: list[str]) -> dict[int, tuple[str, ...]]:
    numbers = {}

    for combination in product(buttons, repeat=3):
        value = simulate_microwave(combination)

        if value not in numbers:
            numbers[value] = combination

    return numbers


def find_reachable_numbers(buttons: list[str]) -> dict[int, list[str]]:
    paths: dict[int, list[str]] = {0: []}
    queue = deque([0])

    while queue:
        value = queue.popleft()
        for button in buttons:
            new_value = button_press(value, button)
            if new_value <= MAX_DISPLAY and new_value not in paths:
                paths[new_value] = paths[value] + [button]
                queue.append(new_value)

    return paths


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Please provide the input file!", file=sys.stderr)
        sys.exit(1)

    buttons = read_file(sys.argv[1])

    print(f"Buttons: {", ".join(buttons)}")

    three_button_numbers = find_three_button_numbers(buttons)
    print(f"Phase 1: {sum(three_button_numbers)}")

    all_button_numbers = find_reachable_numbers(buttons)
    print(f"Phase 2: {sum(all_button_numbers)}")

