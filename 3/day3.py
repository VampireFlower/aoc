from input import input

# input = """\
# #######
# #######
# #######
# #######
# #######
# #######
# #######
# """

width  = len(input.partition("\n")[0])
height = len(input.replace("\n", ""))//width

map = tuple(True if tree == "#" else False for tree in input.replace("\n", ""))

# origin top left
def point(x,y):
    return map[y * width + x]


# part 1
aligned_square_count = sum(
   point(x,y) and point(x+length, y) and point(x, y+length) and point(x+length, y+length)
   for y in range(height)
   for x in range(width)
   for length in range(1, min(width-x, height-y))
)
print("grid-aligned squares:", aligned_square_count)



# part 2
trees = tuple([] for _ in range(height))
for y in range(height):
    for x in range(width):
        if point(x,y):
            trees[y].append(x)

# trees in each column, by row: 
# (
#    [ 7, 11, 17, 29], row 0
#    [40, 60, 67, 74]  row 1
# ) 

def visit(x1,y1,x2,y2):

    vector = x2 - x1, y2 - y1

    if x2 < x1: # counter clockwise. <= if you want to include aligned squares
        x3, y3 = x2 + vector[1], y2 + -vector[0]

    else: # clockwise or aligned
        # x3, y3 = x2 + -offset[1], y2 + offset[0]
        return False 

    if x3 >= width or y3 >= height or not point(x3,y3):
        return False

    x4, y4 = x3 + -vector[0], y3 + -vector[1]

    if x4 >= width or y4 >= height or not point(x4,y4):
        return False

    return True


tilted_square_count = 0
for y, row in enumerate(trees[:-1]): # last row cannot start a square
    for x in row:

        for ny in range(y+1, height): # check all rows below this tree

            for nx in trees[ny]: # check all trees in that row

                tilted_square_count += visit(x, y, nx, ny)

print("rotated squares:", tilted_square_count)
print("total squares:", tilted_square_count+aligned_square_count)