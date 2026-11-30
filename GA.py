import random

N = int(input("Enter number of queens: "))

population_size = int(input("Enter population size: "))
crossover_rate = float(input("Enter crossover rate: "))
mutation_rate = float(input("Enter mutation rate: "))

population = [
    random.sample(range(N), N)
    for _ in range(population_size)
]

def fitness(board):
    conflicts = 0

    for i in range(N):
        for j in range(i + 1, N):

            if abs(board[i] - board[j]) == abs(i - j):
                conflicts += 1

    total_pairs = N * (N - 1) // 2

    return total_pairs - conflicts

def select(population):
    fitness_values = [fitness(x) for x in population]
    total = sum(fitness_values)

    r = random.uniform(0, total)
    current = 0

    for individual, f in zip(population, fitness_values):
        current += f
        if current >= r:
            return individual.copy()

selected = [
    select(population)
    for _ in range(population_size)
]

new_population = []

for i in range(0, population_size, 2):

    p1 = selected[i]
    p2 = selected[(i + 1) % population_size]

    if random.random() < crossover_rate:

        point = random.randint(1, N - 1)

        child1 = p1[:point] + [
            x for x in p2 if x not in p1[:point]
        ]

        child2 = p2[:point] + [
            x for x in p1 if x not in p2[:point]
        ]

    else:
        child1 = p1.copy()
        child2 = p2.copy()

    for child in [child1, child2]:

        for j in range(N):
            if random.random() < mutation_rate:
                k = random.randrange(N)
                child[j], child[k] = child[k], child[j]

    new_population.extend([child1, child2])

best = max(new_population, key=fitness)

print("\nBest Chromosome:", best)
print("Fitness:", fitness(best))

for row in best:
    print(" ".join("Q" if col == row else "." for col in range(N))
