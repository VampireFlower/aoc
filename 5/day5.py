from itertools import product

input = "[1->9] [0->7] [bksp] [*6] [*9] [9] [2] [oct] [/3]"
sample_input = "[9] [*9] [/2] [1->9] [oct] [bksp]"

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


commands = [operator_factory(op[1:-1]) for op in input.split(" ")]

unique_numbers = set()

for i in range(1,4):
    for sequence in product(commands, repeat=i):

        n = 0
        
        for command in sequence:
            n = command(n)


        unique_numbers.add(n)

print(sorted(unique_numbers))
print(len(unique_numbers))
print(sum(unique_numbers))