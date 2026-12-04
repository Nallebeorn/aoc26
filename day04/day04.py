import os.path

example = """?????brgb
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
?o?
?yo?
????gg?
or?????
bgr
o????
?r
????v?g
go?booy"""
examples2 = []

def part1(input: str):
    result = 0
    for barcode in input.strip().splitlines():
        print(barcode)
        length = 1
        while length <= len(barcode):
            if instruction_valid(barcode, length):
                break
            length += 1
        print(length, "\n")
        result += length
    return result

def barcodes_match(barcodea: str, barcodeb: str) -> bool:
    for a, b in zip(barcodea, barcodeb):
        if a != b and a != "?" and b != "?":
            return False
    return True

def str_replace_char_at(s: str, idx: int, new: str) -> str:
    return s[:idx] + new + s[idx+1:]

def instruction_valid(barcode: str, length: int) -> bool:
    instruction = barcode[:length]
    for i in range(length, len(barcode), length):
        segment = barcode[i:i+length]
        if not barcodes_match(instruction, segment):
            return False
        for j in range(len(segment)):
            if instruction[j] == "?" and segment[j] != "?":
                instruction = str_replace_char_at(instruction, j, segment[j])
    return True


def part2(input: str):
    return

print("# Example")
print("## Part 1")
print(part1(example));
print()
print("## Part 2")
for example in examples2:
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
