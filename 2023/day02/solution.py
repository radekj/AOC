from __future__ import annotations

from dataclasses import dataclass

from typing import List


def read_input(filename):
    with open(filename) as f:
        return f.read()


@dataclass
class Part:
    red: int = 0
    green: int = 0
    blue: int = 0


@dataclass
class Game:
    gid: int
    parts: List[Part]

    def is_valid(self):
        for part in self.parts:
            if part.red > 12 or part.green > 13 or part.blue > 14:
                return False
        return True

    def min_red(self):
        return max(part.red for part in self.parts)

    def min_green(self):
        return max(part.green for part in self.parts)

    def min_blue(self):
        return max(part.blue for part in self.parts)


def parse_input(data):
    output = []
    for line in data.splitlines():
        gid, *rest = line.split(":")
        gid = int(gid.split()[1])
        parts = rest[0].split(";")
        game_parts = []
        for part in parts:
            part = part.strip()
            if not part:
                continue
            colors = {}
            for color in part.split(","):
                color = color.strip()
                if not color:
                    continue
                amount, color = color.split()
                colors[color] = int(amount)
            game_parts.append(Part(**colors))
        output.append(Game(gid, game_parts))
    return output


def calculate(data):
    data = parse_input(data)
    ids_sum = 0
    for game in data:
        if game.is_valid():
            ids_sum += game.gid
    return ids_sum


def calculate2(data):
    # 65507 too low
    result = 0
    for game in parse_input(data):
        result += game.min_red() * game.min_green() * game.min_blue()
    return result


def main():
    input_data = read_input("input.txt")
    result = calculate(input_data)
    result2 = calculate2(input_data)
    print("RESULT:", result)
    print("RESULT2:", result2)


if __name__ == "__main__":
    main()
