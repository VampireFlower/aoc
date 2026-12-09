from input import input
from math import ceil
from ctypes import c_int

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

all_neighbors = [[] for _ in ids]

for line in processed:
    
    id, *others = line.split(",")
    light_index = id_to_index[(int(id))]
    
    for other in others:

        other_index = id_to_index[(int(other))]

        all_neighbors[light_index].append(other_index)
        all_neighbors[other_index].append(light_index)

perimiter_length = sum(1 for neighbors in all_neighbors if 2 <= len(neighbors) <= 3)
side_length = (perimiter_length + 4) // 4 # 41

untangled = [c_int(0) for i in range(side_length*side_length)]
unset = set(index_to_id)

def point(x,y):
    return untangled[y * side_length + x]

def print_map():
    print(
        ("\n" + " ".join(" || "  for _ in range(side_length)) + "\n").join(
            [
                "-".join(str(index_to_id[num.value]).zfill(4) for num in untangled[y*side_length:y*side_length+side_length])
                for y in range(side_length)
            ]
        )
    )


# set top left corner
corner_light = next(light_index for light_index in unset if len(all_neighbors[light_index]) == 2)
point(0,0).value = corner_light
unset.remove(corner_light)

for y in range(side_length):
    for x in range(side_length):
        
        if y == 0 and x != 0:
            next_light = next(
                light for light in unset
                if point(x-1,y).value in all_neighbors[light]
                and 2 <= len(all_neighbors[light]) <= 3
            )
            point(x,y).value = next_light
            unset.remove(next_light)
        elif y > 0:
            if x == 0:
                next_light = next(
                    light for light in unset
                    if point(x,y-1).value in all_neighbors[light]
                    and 2 <= len(all_neighbors[light]) <= 3
                )
                point(x,y).value = next_light
                unset.remove(next_light)
            elif x != 0:
                next_light = next(
                    light for light in unset
                    if point(x-1,y).value in all_neighbors[light]
                    and point(x,y-1).value in all_neighbors[light]
                )
                point(x,y).value = next_light
                unset.remove(next_light)

print_map()

print("Center:", index_to_id[point(ceil(side_length//2),ceil(side_length//2)).value])