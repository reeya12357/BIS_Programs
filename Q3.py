
import random
import math

# City coordinates
cities = [(0, 0), (1, 5), (5, 6), (6, 1), (3, 2)]
N = len(cities)

# Calculate distance
def distance(i, j):
    x1, y1 = cities[i]
    x2, y2 = cities[j]
    return math.sqrt((x2-x1)**2 + (y2-y1)**2)

# Distance and pheromone matrices
dist = [[distance(i, j) for j in range(N)] for i in range(N)]
pheromone = [[1.0 for j in range(N)] for i in range(N)]

# ACO parameters
ANTS = 5
ITERATIONS = 50
ALPHA = 1
BETA = 2
RHO = 0.5
Q = 100

best_route = None
best_distance = float('inf')

for iteration in range(ITERATIONS):

    all_routes = []

    for ant in range(ANTS):

        start = random.randrange(N)
        route = [start]
        unvisited = list(range(N))
        unvisited.remove(start)

        # Select next city using probability
        while unvisited:
            current = route[-1]

            probabilities = []
            for city in unvisited:
                tau = pheromone[current][city] ** ALPHA
                eta = (1 / dist[current][city]) ** BETA
                probabilities.append(tau * eta)

            total = sum(probabilities)
            probabilities = [p / total for p in probabilities]

            next_city = random.choices(
                unvisited, weights=probabilities
            )[0]

            route.append(next_city)
            unvisited.remove(next_city)

        # Return to starting city
        route.append(start)

        # Calculate route length
        length = sum(
            dist[route[i]][route[i+1]]
            for i in range(N)
        )

        all_routes.append((route, length))

        if length < best_distance:
            best_distance = length
            best_route = route[:]

    # Pheromone evaporation
    for i in range(N):
        for j in range(N):
            pheromone[i][j] *= (1 - RHO)

    # Pheromone deposit
    for route, length in all_routes:
        deposit = Q / length

        for i in range(N):
            a = route[i]
            b = route[i+1]
            pheromone[a][b] += deposit
            pheromone[b][a] += deposit

print("Best Route:", [city + 1 for city in best_route])
print("Shortest Distance:", round(best_distance, 2))
