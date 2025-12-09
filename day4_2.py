# Read the grid from input4.txt
grid = [list(line.strip()) for line in open("input4.txt").read().splitlines()]

rows = len(grid)
cols = len(grid[0])

# 8 neighboring directions
directions = [
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),          (0, 1),
    (1, -1),  (1, 0), (1, 1)
]

total_removed = 0

while True:
    to_remove = []

    # Find all rolls that are currently accessible
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != "@":
                continue

            neighbors = 0

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if 0 <= nr < rows and 0 <= nc < cols:
                    if grid[nr][nc] == "@":
                        neighbors += 1

            if neighbors < 4:
                to_remove.append((r, c))

    # If none can be removed, we are done
    if not to_remove:
        break

    # Remove all accessible rolls this round
    for r, c in to_remove:
        grid[r][c] = "."

    total_removed += len(to_remove)

print(total_removed)
