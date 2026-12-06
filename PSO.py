import random

dist = [
    [0, 10, 15, 20, 25],
    [10, 0, 12, 18, 20],
    [15, 12, 0, 10, 15],
    [20, 18, 10, 0, 8],
    [25, 20, 15, 8, 0]
]

cities = ['A', 'B', 'C', 'D', 'E']
n = len(cities)

traffic = [
    [0, 5, 2, 8, 6],
    [5, 0, 4, 3, 7],
    [2, 4, 0, 2, 5],
    [8, 3, 2, 0, 1],
    [6, 7, 5, 1, 0]
]

def fitness(route):
    cost = 0
    for i in range(len(route)-1):
        a, b = route[i], route[i+1]
        cost += dist[a][b] + traffic[a][b]
    return cost

def new_route():
    middle = random.sample([1, 2, 3], 3)
    return [0] + middle + [4]

particles = [new_route() for _ in range(10)]
pbest = particles[:]
gbest = min(particles, key=fitness)

w = 0.5
c1 = 1.5
c2 = 1.5

for _ in range(100):
    for i in range(len(particles)):

        route = particles[i][:]

        a, b = random.sample(range(1, 4), 2)
        route[a], route[b] = route[b], route[a]

        if fitness(route) < fitness(particles[i]):
            particles[i] = route

        if fitness(particles[i]) < fitness(pbest[i]):
            pbest[i] = particles[i][:]

        if fitness(pbest[i]) < fitness(gbest):
            gbest = pbest[i][:]

print("Best Route:", " -> ".join(cities[i] for i in gbest))
print("Minimum Travel Cost:", fitness(gbest))
