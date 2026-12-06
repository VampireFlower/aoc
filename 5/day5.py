import sys
sys.setrecursionlimit(10000)

input = "[1->9] [0->7] [bksp] [*6] [*9] [9] [2] [oct] [/3]"
tutorial_input = "[9] [*9] [/2] [1->9] [oct] [bksp]"

def operator_factory(op):

    def a_factory(a):
        return lambda input: input * 10 + a

    def mul_factory(m):
        return lambda input: input * m

    def div_factory(d):
        return lambda input: input // d

    def atob_factory(a,b):
        return lambda input: int(str(input).replace(str(a), str(b)))

    def bksp_factory():
        return lambda input: input // 10

    def oct_factory():
        return lambda input: int(oct(input)[2:])

    if '->' in op:
        return atob_factory(int(op[0]),int(op[3]))

    elif "bksp" in op:
        return bksp_factory()

    elif "oct" in op:
        return oct_factory()

    elif "*" in op:
        return mul_factory(int(op[1]))

    elif "/" in op:
        return div_factory(int(op[1]))

    else:
        return a_factory(int(op))

buttons = [operator_factory(op[1:-1]) for op in input.split(" ")]

def walk(presses_left, value):

    for button in buttons:

        next_value = button(value)

        if presses_left == 0:
            yield value
        else:
            yield from walk(presses_left-1, next_value)

print(
    sum({
        number for num_presses in (1,2,3)
        for number in walk(num_presses, 0)
    })
)


def forever_walk(value, candidates):

    for button in buttons:

        next_value = button(value)

        if next_value > 9999 or next_value in candidates:
            continue # skip this button

        candidates.add(next_value)
        forever_walk(next_value, candidates)

    # iterator ends when all buttons either do nothing or add no new values

    return candidates

print(sum(forever_walk(0, set())))



from itertools import count

def new_solution(steps):
    generations = [{0}]
    for i in steps:
        generations.append(set())
        for number in generations[i]:
            for button in buttons:
                next = button(number)
                if next <= 9999 and not any(next in gen for gen in generations):
                    generations[i+1].add(next)
        if not generations[i+1]:
            break
    return set(v for gen in generations for v in gen)

print(sum(new_solution(range(3))))
print(sum(new_solution(count())))