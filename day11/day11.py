import heapq
import os.path
import time

example = """acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359"""

def parse_instruction(instruction: str):
    split = [s.strip() for s in instruction.split("if")]
    if len(split) == 2:
        operation, condition = split
    else:
        operation, condition = split[0], None

    if "acc = acc +" in operation:
        acc_sign, operand = 1, int(operation.split()[-1])
    elif "- acc" in operation:
        acc_sign, operand = -1, int(operation.split()[2])
    else:
        raise ValueError("Unparsable instruction")

    comparator = condition.split()[-2] if condition else None
    refvalue = int(condition.split()[-1]) if condition else 0

    return (acc_sign, operand, comparator, refvalue)

def evaluate_condition(acc: int, comparator: str | None, refvalue: int):
    match comparator:
        case ">":
            return acc > refvalue
        case "<":
            return acc < refvalue
        case _:
            return True

def part1(input: str):
    software = [parse_instruction(line) for line in input.strip().splitlines()]
    acc = 2026
    for acc_sign, operand, comparator, refvalue in software:
        if evaluate_condition(acc, comparator, refvalue):
            acc = acc * acc_sign + operand
    return acc


def part2(input: str):
    software = [parse_instruction(line) for line in input.strip().splitlines()]
    count = 0
    candidates = [2026]
    for idx in reversed(range(len(software))):
        acc_sign, operand, comparator, refvalue = software[idx]
        new_candidates = []
        for acc in candidates:
            prev_acc = (acc - operand) * acc_sign
            could_pass = evaluate_condition(prev_acc, comparator, refvalue)
            could_fail = not evaluate_condition(acc, comparator, refvalue)
            if could_pass:
                new_candidates.append(prev_acc)
            if could_fail:
                new_candidates.append(acc)
            if could_pass and could_fail:
                count += 1
                print(count, len(candidates))
        candidates = new_candidates
    # result.sort()
    # print(result)
    return count



print("# Example")
print("## Part 1")
print(part1(example))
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


# 100 000 000 000 000
