from __future__ import annotations

import math
from operator import add, pow, mul
from dataclasses import  dataclass
from functools import partial

@dataclass
class Monkey:
    items: list[mpz]
    operation: callable
    test_div: int
    test_true: int
    test_false: int
    insp: int = 0


rep = int

INPUT = [
    Monkey([rep(i) for i in [91, 58, 52, 69, 95, 54]], partial(mul , rep(13)), rep(7), rep(1), rep(5)),
    Monkey([rep(i) for i in [80, 80, 97, 84]], partial(lambda p, x: pow(x, p), rep(2)), rep(3), rep(3), rep(5)),
    Monkey([rep(i) for i in [86, 92, 71]], partial(add, rep(7)), rep(2), rep(0), rep(4)),
    Monkey([rep(i) for i in [96, 90, 99, 76, 79, 85, 98, 61]], partial(add , rep(4)), rep(11), rep(7), rep(6)),
    Monkey([rep(i) for i in [60, 83, 68, 64, 73]], partial(mul , rep(19)), rep(17), rep(1), rep(0)),
    Monkey([rep(i) for i in [96, 52, 52, 94, 76, 51, 57]], partial(add , rep(3)), rep(5), rep(7), rep(3)),
    Monkey([rep(i) for i in [75]], partial(add , rep(5)), rep(13), rep(4), rep(2)),
    Monkey([rep(i) for i in [83, 75]], partial(add , rep(1)), rep(19), rep(2), rep(6)),
]

def calculate(data):
    result = 0
    monkeys = data
    rounds = 20
    for _ in range(rounds):
        for monkey in monkeys:
            while monkey.items:
                worry = monkey.items.pop(0)
                monkey.insp += 1
                new_worry = monkey.operation(worry)
                if new_worry % monkey.test_div:
                    monkeys[monkey.test_false].items.append(new_worry)
                else:
                    monkeys[monkey.test_true].items.append(new_worry)
    activity = sorted([monkey.insp for monkey in monkeys], reverse=True)
    result = activity[0] * activity[1]
    return result

def calculate2(data):
    result = 0
    monkeys = data
    rounds = 10000

    lcm = math.lcm(*[monkey.test_div for monkey in monkeys])

    for _ in range(rounds):
        print(_)
        for monkey in monkeys:
            while monkey.items:
                worry = monkey.items.pop(0)
                monkey.insp += 1
                new_worry = monkey.operation(worry)

                new_worry = new_worry % lcm

                if new_worry % monkey.test_div:
                    monkeys[monkey.test_false].items.append(new_worry)
                else:
                    monkeys[monkey.test_true].items.append(new_worry)
    activity = sorted([monkey.insp for monkey in monkeys], reverse=True)
    result = activity[0] * activity[1]
    return result


def main():
    data = INPUT
    # result = calculate(data)
    # print("RESULT:", result)
    result2 = calculate2(data)
    print("RESULT2:", result2)


if __name__ == "__main__":
    main()
