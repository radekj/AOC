import operator
from collections import Counter
from functools import reduce


def get_raw_input(filename="input.txt"):
    with open(filename, "r") as f:
        return f.read()


def main():
    raw_data = get_raw_input()
    data = [int(i) for i in raw_data.split()]
    counter = Counter(data)
    most_commons = [item[0] for item in counter.most_common(3)]
    least_commons = [item[0] for item in counter.most_common()[-3:]]
    most_commons_result = reduce(operator.mul, most_commons)
    least_commons_result = reduce(operator.mul, least_commons)
    print("most_commons: ", most_commons_result)
    print("least_commons: ", least_commons_result)


if __name__ == "__main__":
    main()
