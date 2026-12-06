
import random
import math

dist = [
    [0, 10, 15, 20, 12],
    [10, 0, 35, 25, 18],
    [15, 35, 0, 30, 22],
    [20, 25, 30, 0, 28],
    [12, 18, 22, 28, 0]
]

n = len(dist)
nests = 10
iterations = 100
pa = 0.25

def fitness(route):
    total = 0
    for i in range(n):
        total += dist[route[i]][route[(i + 1) % n]]
    return total

def new_route():
    return random.sample(range(n), n)

population = [new_route() for _ in range(nests)]

for _ in range(iterations):

    for i in range(nests):
        cuckoo = population[i][:]

        a, b = random.sample(range(n), 2)
        cuckoo[a], cuckoo[b] = cuckoo[b], cuckoo[a]

        j = random.randrange(nests)

        if fitness(cuckoo) < fitness(population[j]):
            population[j] = cuckoo

    population.sort(key=fitness)
    for i in range(int(pa * nests)):
        population[-(i + 1)] = new_route()

    population.sort(key=fitness)

best = population[0]

cities = ['A', 'B', 'C', 'D', 'E']
route = [cities[i] for i in best]
route.append(route[0])

print("Best Route:", " -> ".join(route))
print("Minimum Distance:", fitness(best))
