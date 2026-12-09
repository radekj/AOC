import math


def get_raw_input(filename="input.txt"):
    with open(filename, "r") as f:
        return f.read().split()


def gen_password(seed, pass_start, pass_len):
    password = seed + seed[0]
    step = 1

    while len(password) < pass_start + pass_len:
        step += 1

        part = password[step - 1 : step + step - 1]
        password += part[::-1]

    password = password[pass_start - 1 : pass_start + pass_len - 1]

    return password


def gen_password_optimized(seed, steps, offset, pass_len):
    password = seed
    pass_range = (offset, offset + pass_len)

    def _gen_next_part(prev_part, password):
        if not prev_part:
            next_part = password[:1]
        elif len(prev_part) == 1:
            next_part = password[:2][::-1]
        else:
            prefix = password[:2][::-1]
            next_part = prefix + prev_part[:-1]
        return next_part

    step = 0
    prev_part = ""
    prev_part_range = (len(seed), len(seed))

    while step <= steps:
        next_part = _gen_next_part(prev_part, password)
        next_part_range = (prev_part_range[1], prev_part_range[1] + len(next_part))

        span = (prev_part_range[0], next_part_range[1])
        if pass_range[0] > span[0] and pass_range[1] < span[1]:
            part = prev_part + next_part
            return part[pass_range[0] - span[0] - 1 : pass_range[1] - span[0] - 1]

        prev_part = next_part
        prev_part_range = next_part_range

        step += 1
        password = password[min(len(prev_part), 2) :]

        if len(password) < steps * 2 + 1000:
            password += next_part

        print((step / steps) * 100)
        # print(next_part)

    return password


def count_steps(offset, seed_len, pass_len):
    """
    seed_len + (n * (n+1)) / 2 = pass_len
    n^2 + n - 2 * (steps - seed) = 0
    """

    c = 2 * ((offset + pass_len) - seed_len)
    delta = 1 + 4 * c
    return int((-1 + math.sqrt(delta)) / 2)


def password_length_after_n_steps(seed_len, n):
    return seed_len + ((n * (n + 1)) / 2)


def solution1():
    seed = "vgbkdrqc"
    pass_start = 2222
    pass_len = 16

    return gen_password(seed, pass_start, pass_len)


def solution2():
    pass_start = 1279
    offset = 100_000_000_000_000
    offset = offset + pass_start
    seed = "vgbkdrqc"
    pass_len = 16

    counted_steps = count_steps(offset, len(seed), pass_len)

    password = gen_password_optimized(seed, counted_steps, offset, pass_len)

    return password


def main():
    result1 = solution1()
    # vvbgdvckbqrdkvcq
    print(result1)

    result2 = solution2()
    print(result2)


if __name__ == "__main__":
    main()
