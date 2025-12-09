grid = open("input4.txt").read().splitlines()

rows = len(grid)
cols = len(grid[0])

directions = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),          (0, 1),
    (1, -1),  (1, 0), (1, 1)
]

count = 0

for r in range(rows):
    for c in range(cols):
        if grid[r][c] == "@":
            neighbors = 0

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    if grid[nr][nc] == "@":
                        neighbors += 1

            if neighbors < 4:
                count += 1

print(count)
