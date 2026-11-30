import random

WOLVES = 10
JOBS = 5
MACHINES = 2
ITERATIONS = 100

processing = [4, 6, 3, 5, 2]


# Calculate fitness (makespan)
def fitness(pos):
    load = [0] * MACHINES

    # Sort jobs according to wolf positions
    order = sorted(range(JOBS), key=lambda i: pos[i])

    # Assign jobs to the least loaded machine
    for job in order:
        m = load.index(min(load))
        load[m] += processing[job]

    return max(load)


# Initialize wolf population
wolves = [
    [random.random() for _ in range(JOBS)]
    for _ in range(WOLVES)
]

# Evaluate initial population
scores = [fitness(w) for w in wolves]

# Identify alpha, beta and delta
def get_leaders():
    ranked = sorted(range(WOLVES), key=lambda i: scores[i])
    return (
        wolves[ranked[0]][:],
        wolves[ranked[1]][:],
        wolves[ranked[2]][:]
    )


alpha, beta, delta = get_leaders()

# GWO iterations
for t in range(ITERATIONS):

    a = 2 - 2 * t / ITERATIONS

    for i in range(WOLVES):
        for j in range(JOBS):

            positions = []

            for leader in [alpha, beta, delta]:

                r1 = random.random()
                r2 = random.random()

                A = 2 * a * r1 - a
                C = 2 * r2

                D = abs(C * leader[j] - wolves[i][j])

                X = leader[j] - A * D

                positions.append(X)

            # Update wolf position
            wolves[i][j] = sum(positions) / 3

            # Maintain search boundaries
            wolves[i][j] = max(0, min(1, wolves[i][j]))

        scores[i] = fitness(wolves[i])

    # Update leaders
    alpha, beta, delta = get_leaders()


# Display best solution
print("Best Job Scheduling Solution")

order = sorted(range(JOBS), key=lambda i: alpha[i])

load = [0] * MACHINES
assigned = [[] for _ in range(MACHINES)]

for job in order:
    m = load.index(min(load))
    assigned[m].append(job + 1)
    load[m] += processing[job]

for i in range(MACHINES):
    print("Machine", i + 1, ":", assigned[i])
    print("Total Processing Time:", load[i])

print("Minimum Makespan:", max(load))
