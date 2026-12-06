import random

jobs = [4, 3, 2, 7, 5, 6]

rows = 3
cols = 3
iterations = 100

def new_cell():
    return [random.randint(0, 2) for _ in jobs]

def fitness(solution):
    machines = [0, 0, 0]

    for i in range(len(jobs)):
        machines[solution[i]] += jobs[i]

    makespan = max(machines)
    return 1 / (1 + makespan)

grid = [[new_cell() for _ in range(cols)] for _ in range(rows)]

for _ in range(iterations):

    new_grid = []

    for i in range(rows):
        new_row = []

        for j in range(cols):

            current = grid[i][j][:]

            neighbors = []

            for x in range(max(0, i-1), min(rows, i+2)):
                for y in range(max(0, j-1), min(cols, j+2)):
                    neighbors.append(grid[x][y])

            best = max(neighbors, key=fitness)

            updated = best[:]

            k = random.randrange(len(jobs))
            updated[k] = random.randint(0, 2)

            if fitness(updated) > fitness(current):
                current = updated

            new_row.append(current)

        new_grid.append(new_row)

    grid = new_grid

best = max(
    [cell for row in grid for cell in row],
    key=fitness
)

machines = [0, 0, 0]

for i in range(len(jobs)):
    machines[best[i]] += jobs[i]

print("Job Processing Times:", jobs)
print("Best Job Assignment:", best)

for i in range(3):
    print("Machine", i+1, ":", machines[i], "hours")

print("Minimum Makespan:", max(machines), "hours")
