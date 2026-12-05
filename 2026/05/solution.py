import itertools


def get_raw_input(filename="input.txt"):
    with open(filename, "r") as f:
        return f.read()


class Display:
    def __init__(self, init_state=0):
        self.state = init_state
        self.limit = 9999

    def __repr__(self):
        return str(self.current_state)

    @property
    def current_state(self):
        return self.state

    @property
    def state_str(self):
        return str(self.state)

    def update_state(self, new):
        if new <= self.limit:
            self.state = new

    def number(self, num):
        if self.state == 0:
            self.update_state(num)
        else:
            self.update_state(self.state * 10 ** (len(str(num))) + num)

    def multiply(self, num):
        if self.state != 0:
            self.update_state(self.state * num)

    def divide(self, num):
        if self.state != 0:
            self.update_state(self.state // num)

    def replace(self, from_, to):
        new_state = int(self.state_str.replace(str(from_), str(to)))
        self.update_state(new_state)

    def oct(self):
        if self.state != 0:
            new_state = int(oct(self.state)[2:])
            self.update_state(new_state)

    def backspace(self):
        if len(self.state_str) == 1:
            self.update_state(0)
        else:
            self.update_state(int(self.state_str[:-1]))

    def press_button(self, button):
        instr = button.strip("[]")
        if instr == "oct":
            self.oct()
        elif instr == "bksp":
            self.backspace()
        elif instr.startswith("*"):
            self.multiply(int(instr[1:]))
        elif instr.startswith("/"):
            self.divide(int(instr[1:]))
        elif "->" in instr:
            from_, to = instr.split("->")
            self.replace(int(from_), int(to))
        else:
            self.number(int(instr))

        return self.state

    def press_buttons(self, buttons):
        for button in buttons.split():
            self.press_button(button)


def solution1():
    data = get_raw_input()
    results = []

    for permutation in itertools.chain(
        itertools.product(data.split(), repeat=3),
        itertools.product(data.split(), repeat=2),
        itertools.product(data.split(), repeat=1),
    ):
        disp = Display()
        buttons = " ".join(permutation)
        disp.press_buttons(buttons)
        result = disp.state
        if result not in results:
            results.append(result)

    print(sorted(results))
    return sum(results)


def solution2():
    data = get_raw_input()
    buttons = data.split()
    disp = Display()

    next_states = [0]
    visited_states = []

    while next_states:
        next_state = next_states.pop(0)
        visited_states.append(next_state)

        for button in buttons:
            disp = Display(next_state)
            result = disp.press_button(button)

            if result not in visited_states and result not in next_states:
                next_states.append(result)

    return sum(visited_states)


def main():
    result1 = solution1()
    print(result1)

    result2 = solution2()
    print(result2)


if __name__ == "__main__":
    main()
