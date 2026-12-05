X = "?"


def get_raw_input(filename="input.txt"):
    with open(filename, "r") as f:
        return f.read().strip().split()


def _cmp(barcode, composite, part_len):
    diffs = {}

    if len(set(barcode.replace(X, ""))) == 1:
        return True

    for idx, (i, j) in enumerate(zip(barcode, composite)):
        if i == X:
            continue

        if i != j:
            if j != X:
                return False
            else:
                diff = idx % part_len
                difference_at_position = diffs.get(diff)

                if difference_at_position and difference_at_position != i:
                    return False
                else:
                    diffs[diff] = i

    return True


def _match(barcode, part):
    if not part:
        return False

    composite = ""
    while len(barcode) > len(composite):
        composite += part

    return _cmp(barcode, composite[: len(barcode)], len(part))


def get_instructions(barcode):
    instr_len = 0
    part = ""

    while not _match(barcode, part):
        instr_len += 1
        part = barcode[:instr_len]

    return part


def solution1():
    barcodes = get_raw_input("input.txt")
    instructions = []

    for barcode in barcodes:
        instruction = get_instructions(barcode)
        instructions.append(instruction)

    return sum([len(i) for i in instructions])


def solution2():
    barcodes = get_raw_input("input.txt")
    barcode = "".join(barcodes)
    return get_instructions(barcode)


def main():
    result1 = solution1()
    print(result1)

    result2 = solution2()
    print(len(result2))


if __name__ == "__main__":
    main()
