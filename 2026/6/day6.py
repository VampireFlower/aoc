from input import input
from math import ceil

# input = """\
# 7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3"""

processed = input.replace("-", ",").splitlines()

ids = sorted({
    int(v) for line in processed
    for v in line.split(",")
})

index_to_id = {i:v for i,v in enumerate(ids)}
id_to_index = {v:i for i,v in enumerate(ids)}

# a list of the neighbors for each light
relationships = [[] for _ in index_to_id]

for line in processed:
    
    this, *others = line.split(",")
    this_index = id_to_index[(int(this))]
    
    for other in others:

        other_index = id_to_index[(int(other))]
        relationships[this_index].append(other_index)
        relationships[other_index].append(this_index)

perimiter_length = sum(1 for neighbors in relationships if 2 <= len(neighbors) <= 3)
side_length = (perimiter_length + 4) // 4 # 41

untangled = [_ for _ in range(side_length*side_length)]

def point(x,y):
    return untangled[y * side_length + x]




print(
    "\n".join(
        [
            "-".join(str(num).zfill(4) for num in untangled[y*side_length:y*side_length+side_length]) + "\n" + " ".join(" || "  for _ in range(side_length))
            for y in range(side_length)
        ]
    )
)

center = point(ceil(side_length//2),ceil(side_length//2))
print(center)