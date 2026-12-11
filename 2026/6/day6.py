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


unset = set(index_to_id)

class Map:

    def __init__(self):
        self.map = [c_int(0) for i in range(side_length*side_length)]

    def __str__(self):
        return ("\n" + " ".join(" || "  for _ in range(side_length)) + "\n").join(
            [
                "-".join(str(index_to_id[num.value]).zfill(4) for num in self.map[y*side_length:y*side_length+side_length])
                for y in range(side_length)
            ]
        )
    
    def position_of(self, id):
        y,x = divmod(next(i for i, n in enumerate(self.map) if index_to_id[n.value] == id), side_length)
        return x,y
    
    def point(self, x, y):
        if 0 <= x < side_length or 0 <= y < side_length:
            return self.map[y * side_length + x]            
        else:
            return c_int(-1)
    
    def rotate_90(self):

        new = Map()

        for old_x in range(side_length):
            for new_x, old_y in enumerate(range(side_length - 1, -1, -1)):
                new.point(new_x,old_x).value = self.point(old_x,old_y).value

        return new
    
    def flip(self):

        new = Map()

        for y in range(side_length):
            for new_x, old_x in enumerate(range(side_length - 1, -1, -1)):
                new.point(new_x,y).value = self.point(old_x,y).value

        return new


untangled = Map()

# part 1
for y in range(side_length):
    for x in range(side_length):

        if y == 0:
            if x == 0:
                next_light = next(
                    light_index for light_index in unset
                    if len(all_neighbors[light_index]) == 2
                )
            else:
                next_light = next(
                    light for light in unset
                    if untangled.point(x-1,y).value in all_neighbors[light]
                    and 2 <= len(all_neighbors[light]) <= 3
                )
        else:
            if x == 0:
                next_light = next(
                    light for light in unset
                    if untangled.point(x,y-1).value in all_neighbors[light]
                    and 2 <= len(all_neighbors[light]) <= 3
                )
            else:
                next_light = next(
                    light for light in unset
                    if untangled.point(x-1,y).value in all_neighbors[light]
                    and untangled.point(x,y-1).value in all_neighbors[light]
                )
        untangled.point(x,y).value = next_light
        unset.remove(next_light)

print(str(untangled))
print("Center:", index_to_id[untangled.point(ceil(side_length//2),ceil(side_length//2)).value])
# print(str(untangled.rotate_90()))

"""
The light with ID 1 goes at coordinates 47,30.
The light with ID 2 goes at coordinates 29,59.
The light with ID 3 goes at coordinates 56,35.
"""
def correct_orientation(map):

    one_to_two = (-18,29)
    two_to_three = (27, -24)
    three_to_one = (-9, -5)

    for _ in range(2):
        for _ in range (4):
            x, y = map.position_of(1)
            assert index_to_id[map.point(x,y).value] == 1
            two = map.point(x + one_to_two[0],y + one_to_two[1])
            if two.value == id_to_index[2]:
                three = map.point(x + one_to_two[0] + two_to_three[0],y + one_to_two[1] + two_to_three[1])
                if three.value == id_to_index[3]:
                    return map
            map = map.rotate_90()
        map = map.flip()


untangled = correct_orientation(untangled)
x1, y1 = untangled.position_of(1)
x2, y2 = untangled.position_of(2026)
print(f"2026 is at ({47 + x2 - x1},{30 + y2 - y1})")
