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


def gen_password_optimized(seed, steps):
    password = seed

    def _gen_next_part(prev_part, password):
        prefix = password[0:2][::-1]
        next_part = prefix + prev_part[:-1]
        return next_part, password

    password = seed[1:] + seed[0]
    prev_part = "1"
    step = 1

    while step <= steps:
        next_part, password = _gen_next_part(prev_part, password)
        step += 1
        prev_part = next_part
        password = password[2:]

        if len(password) < steps * 2:
            password += next_part

        print((step / steps) * 100)
        # print(len(password), len(next_part))

    return next_part, password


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
    pass_start = 1279
    pass_len = 16

    return gen_password(seed, pass_start, pass_len)


def solution2():
    pass_start = 1279
    offset = 0
    offset = offset + pass_start
    seed = "vgbkdrqc"
    pass_len = 16

    # pass_start = 1279
    # offset = 0
    # offset = offset + pass_start
    # seed = "vgbkdrqc"
    # pass_len = 16

    counted_steps = count_steps(offset, len(seed), pass_len)
    # 14_142_135
    # pass_len_after_processing = password_length_after_n_steps(len(seed), counted_steps)
    # 99_999_998_250_188

    # shift = pass_len_after_processing - offset
    # # 1_749_812

    next_part, password = gen_password_optimized(seed, counted_steps)

    return password[
        offset - counted_steps * 2 - 2 : offset - counted_steps * 2 + pass_len - 2
    ]


def main():
    # result1 = solution1()
    # # vvbgdvckbqrdkvcq
    # print(result1)

    result2 = solution2()
    print(result2)


if __name__ == "__main__":
    main()
