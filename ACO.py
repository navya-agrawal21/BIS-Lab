import random

dist = [
    [0, 10, 15, 20, 12],
    [10, 0, 35, 25, 18],
    [15, 35, 0, 30, 22],
    [20, 25, 30, 0, 28],
    [12, 18, 22, 28, 0]
]

cities = ['A', 'B', 'C', 'D', 'E']
n = len(cities)

ants = 10
iterations = 100
alpha = 1
beta = 2
rho = 0.5
Q = 100

pheromone = [[1 for j in range(n)] for i in range(n)]

best_route = None
best_distance = float('inf')

for _ in range(iterations):

    all_routes = []

    for ant in range(ants):

        route = [random.randrange(n)]

        while len(route) < n:

            current = route[-1]
            allowed = [i for i in range(n) if i not in route]

            weights = [
                pheromone[current][j]**alpha *
                (1 / dist[current][j])**beta
                for j in allowed
            ]

            next_city = random.choices(
                allowed, weights=weights
            )[0]

            route.append(next_city)

        distance = sum(
            dist[route[i]][route[(i+1) % n]]
            for i in range(n)
        )

        all_routes.append((route, distance))

        if distance < best_distance:
            best_distance = distance
            best_route = route[:]

    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - rho)

    for route, distance in all_routes:
        for i in range(n):
            a = route[i]
            b = route[(i+1) % n]
            pheromone[a][b] += Q / distance
            pheromone[b][a] += Q / distance

result = [cities[i] for i in best_route]
result.append(result[0])

print("Best Route:", " -> ".join(result))
print("Minimum Distance:", best_distance)
