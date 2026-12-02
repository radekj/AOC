from __future__ import annotations


def read_input(filename):
    with open(filename) as f:
        return f.read()


def parse_input(raw_data):
    winning = []
    mine = []
    for line in raw_data.splitlines():
        w, m = line.split(" | ")
        w = w.split(":")[1].strip()
        winning.append(set([int(x) for x in w.split()]))
        mine.append(set([int(x) for x in m.split()]))
    return winning, mine


def get_number_of_wins(winning, mine):
    return len(winning.intersection(mine))


def calculate(data):
    result = 0
    winning, mine = parse_input(data)
    for game in range(len(winning)):
        number_of_wins = get_number_of_wins(winning[game], mine[game])
        if number_of_wins > 0:
            print(number_of_wins)
            # import pdb; pdb.set_trace()  # fmt: skip
            result += 2 ** (number_of_wins - 1)
    return result


def calculate2(data):
    winning, mine = parse_input(data)
    games = {}
    cards = [1] * len(winning)
    for game in range(len(winning)):
        number_of_wins = get_number_of_wins(winning[game], mine[game])
        games[game] = number_of_wins
        for _ in range(cards[game]):
            for i in range(number_of_wins):
                cards[game + i + 1] += 1
    return sum(cards)


def main():
    input_data = read_input("input.txt")
    result = calculate(input_data)
    result2 = calculate2(input_data)
    print("RESULT:", result)
    print("RESULT2:", result2)


if __name__ == "__main__":
    main()
