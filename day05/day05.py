import os.path

example = """[9] [*9] [/2] [1->9] [oct] [bksp]"""

example2 = """"""

class Op:
    PSH = 0
    MUL = 1
    DIV = 2
    RPL = 3
    OCT = 4
    POP = 5

def parse_button(button: str):
    content = button.strip("[]")
    if content.startswith("*"):
        return (Op.MUL, int(content[1:]))
    elif content.startswith("/"):
        return (Op.DIV, int(content[1:]))
    elif content == "oct":
        return (Op.OCT,)
    elif content == "bksp":
        return (Op.POP,)
    elif "->" in content:
        a, b = content.split("->")
        return (Op.RPL, a, b)
    else:
        return (Op.PSH, int(content))

def parse_input(input: str):
    return [parse_button(button) for button in input.strip().split()]

def evaluate_button(button, value: int) -> int:
    match button:
        case Op.PSH, x:
            return value * 10 + x
        case Op.MUL, x:
            return value * x
        case Op.DIV, x:
            return value // x
        case Op.RPL, a, b:
            return int(str(value).replace(a, b))
        case (Op.OCT,):
            return int(format(value, "o"))
        case (Op.POP,):
            return value // 10
        case _:
            raise ValueError("Unreachable")

def part1(input: str):
    buttons = parse_input(input)
    value = 0

    reachable = {0}
    for _ in range(3):
        for value in set(reachable):
            for button in buttons:
                reachable.add(evaluate_button(button, value))
                # print(_, value, button, reachable)
    print(reachable)
    return sum(reachable)

def part2(input: str):
    buttons = parse_input(input)
    value = 0

    reachable = {0}
    next = [0]
    while next:
        value = next.pop()
        for button in buttons:
            next_value = evaluate_button(button, value)
            if next_value not in reachable and next_value < 10000:
                reachable.add(next_value)
                next.append(next_value)
    # print(reachable)
    return sum(reachable)

print("# Example")
print("## Part 1")
print(part1(example));
print()
print("## Part 2")
print(part2(example))
print()

print("# input.txt")
with open(os.path.join(os.path.dirname(__file__), "input.txt"), "r") as f:
    input = f.read()

print("## Part 1")
print(part1(input))
print()
print("## Part 2")
print(part2(input))
