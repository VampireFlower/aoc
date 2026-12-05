from input import input
from itertools import count, cycle, islice

def part_1():
    def to_roygbv(i):
        out = []
        while True:
            i, digit = divmod(i, 7)
            out.append(
                ("r", "r", "o", "y", "g", "b", "v")[digit]
            )
            if i == 0:
                break
        return "".join(out)


    def verify(candidate, code):
        for c1, c2 in zip(cycle(candidate), code):
            if c2 == "?":
                continue
            if c1 != c2:
                return False
        return True


    inputs = 0
    for barcode in input.split("\n"):
        for i in count():
            candidate = to_roygbv(i)
            if verify(candidate, barcode):
                inputs += len(candidate)
                break

    return inputs

#print(part_1())


input = input.replace("\n", "")

def part_2():
    
    for length in count(1):
        
        candidate = [None] * length

        for i in range(length):
            
            for color in ("r", "o", "y", "g", "b", "v"):
                if all(color == x or x == "?" for x in input[i::length]):
                    candidate[i] = color

            if candidate[i] is None:
                break

        if all(color is not None for color in candidate):
            break

    print(candidate)
    return len(candidate)

print(part_2())