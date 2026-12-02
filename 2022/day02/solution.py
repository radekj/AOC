from __future__ import annotations

points = {
    "X": 1,
    "Y": 2,
    "Z": 3,
}

symbol_map = {
    "X": "A",
    "Y": "B",
    "Z": "C",
}

# A = "rock" = 1
# B = "paper" = 2
# C = "scissors" = 3

def outcome(opp, my):
    result = 0
    my_symbol = symbol_map[my]
    if opp == my_symbol:
        result = 3
    elif (opp == "A" and my_symbol == "B") or (opp == "B" and my_symbol == "C") or (opp == "C" and my_symbol == "A"):
        result = 6
    return result

def read_input(filename):
    with open(filename) as f:
        return f.read()


def calculate(data):
    result = 0
    for item in data.splitlines():
        opp, my = item.split()
        result += outcome(opp, my) + points[my]
    return result

def my_choice(opp, out):
    if out == 0:
        if opp == "A":
            return 3
        elif opp == "B":
            return 1
        else:
            return 2
    elif out == 3:
        if opp == "A":
            return 1
        elif opp == "B":
            return 2
        else:
            return 3
    elif out == 6:
        if opp == "A":
            return 2
        elif opp == "B":
            return 3
        else:
            return 1


def calculate2(data):
    result = 0
    outcomes = {
        "X": 0,
        "Y": 3,
        "Z": 6
    }
    for item in data.splitlines():
        opp, my = item.split()
        out = outcomes[my]
        result += my_choice(opp, out) + out
    return result


def main():
    input_data = read_input("input.txt")
    result = calculate(input_data)
    result2 = calculate2(input_data)
    print("RESULT:", result)
    print("RESULT2:", result2)

if __name__ == "__main__":
    main()
