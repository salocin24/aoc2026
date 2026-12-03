

with open("input.txt", "r", encoding="utf-8") as file:
    grid = [list(line) for line in file.read().splitlines()]

# grid = [
#     [1,0,0,0,1],
#     [0,0,0,0,0],
#     [0,0,0,0,0],
#     [0,0,0,0,0],
#     [1,0,0,0,1],
# ]

def count_all_squares(grid):
    points = set()
    squares = 0
    for r, row in enumerate(grid):
        for c, val in enumerate(row):
            if val == "#":
                points.add((r, c))
    point_list = list(points)
    square_count = 0

    for i in range(len(point_list)):
        x1, y1 = point_list[i]
        for j in range(len(point_list)):
            if i == j:
                continue
            x2, y2 = point_list[j]

            dx, dy = x2 - x1, y2 - y1

            p3 = (x1 - dy, y1 + dx)
            p4 = (x2 - dy, y2 + dx)

            if p3 in points and p4 in points:
                square_count += 1
    return square_count // 4

print(count_all_squares(grid))