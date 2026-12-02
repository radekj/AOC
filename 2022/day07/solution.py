from __future__ import annotations

from collections import defaultdict
from dataclasses import  dataclass

def read_input(filename):
    with open(filename) as f:
        return f.read()


def parse_command(line):
    command, arg = None, None
    command_parts = line.split()
    if len(command_parts) == 2:
        command = command_parts[1]
    else:
        command, arg = command_parts[1], command_parts[2]
    return command, arg

@dataclass
class TreeItem:
    name: str
    size: int


def build_tree(data):
    tree = defaultdict(defaultdict)
    path = []
    for line in data.splitlines():
        if line.startswith("$"):
            command, arg = parse_command(line)
            if command == "cd":
                if arg == "/":
                    tree[arg] = defaultdict(defaultdict)
                    current_dir = tree[arg]
                    path = [arg]
                elif arg == "..":
                    path = path[:-1]
                else:
                    path.append(arg)
                    current_dir = tree
                    for i in path:
                        current_dir = current_dir[i]
            elif command == "ls":
                continue
        else:
            size, name = line.split()
            if size == "dir":
                item = defaultdict(defaultdict)
            else:
                item = TreeItem(name=name, size=int(size))
            current_dir[name] = item
    return tree

def count_sizes(tree, sizes):
    size = 0
    for k, v in tree.items():
        if isinstance(v, dict):
            size += count_sizes(v, sizes)
        else:
            size += v.size
    sizes.append(size)
    return size

def calculate(data):
    result = 0
    sizes = []
    tree = build_tree(data)
    count_sizes(tree, sizes)

    for size in sizes:
        if size <= 100000:
            result += size
    return result


def calculate2(data):
    result = 0
    sizes = []
    tree = build_tree(data)
    count_sizes(tree, sizes)

    fs = 70000000
    required = 30000000
    used = sizes[-1]
    free = fs - used
    to_release = required - free

    result = min([i for i in sizes if i > to_release])

    return result


def main():
    input_data = read_input("input.txt")
    # result = calculate(input_data)
    # print("RESULT:", result)
    result2 = calculate2(input_data)
    print("RESULT2:", result2)


if __name__ == "__main__":
    main()
