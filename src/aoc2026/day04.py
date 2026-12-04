import sys

FILLER_COLOR = "r"

def read_file(file_name: str) -> list[str]:
    with open(file_name) as f:
        return f.read().splitlines()


def create_print_instructions(barcode: str) -> str:
    length = len(barcode)

    for i in range(1, length + 1):
        instructions = [""] * i

        for j, color in enumerate(barcode):
            if color == "?":
                continue

            slot = j % i
            if instructions[slot] == "":
                instructions[slot] = color
            elif instructions[slot] != color: # conflict
                break

        else:
            return "".join(c or FILLER_COLOR for c in instructions)

    raise ValueError("barcode must not be empty")


def count_print_instructions(barcodes: list[str]) -> int:
    return sum(len(create_print_instructions(code)) for code in barcodes)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Please provide the input file!", file=sys.stderr)
        sys.exit(1)

    barcodes = read_file(sys.argv[1])
    big_barcode = "".join(barcodes)

    print(f"Phase 1: {count_print_instructions(barcodes)}")
    print(f"Phase 2: {len(create_print_instructions(big_barcode))}")

