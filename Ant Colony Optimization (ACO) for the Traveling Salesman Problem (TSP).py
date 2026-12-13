
import random
import math

# City coordinates
cities = [
    (0, 0),
    (1, 5),
    (5, 6),
    (6, 1),
    (3, 2)
]

n = len(cities)

# Calculate Euclidean distance
distance = [[0] * n for _ in range(n)]

for i in range(n):
    for j in range(n):
        distance[i][j] = math.sqrt(
            (cities[i][0] - cities[j][0]) ** 2 +
            (cities[i][1] - cities[j][1]) ** 2
        )

# Parameters
num_ants = 5
alpha = 1
beta = 2
rho = 0.5
Q = 100
iterations = 50

# Initialize pheromone matrix
pheromone = [[1.0] * n for _ in range(n)]

random.seed(42)

best_route = None
best_distance = float('inf')

# ACO algorithm
for iteration in range(iterations):

    all_routes = []

    for ant in range(num_ants):

        # Random starting city
        start = random.randrange(n)
        route = [start]

        unvisited = set(range(n))
        unvisited.remove(start)

        # Construct route
        while unvisited:

            current = route[-1]
            candidates = list(unvisited)

            # Calculate selection weights
            weights = []

            for city in candidates:
                eta = 1 / distance[current][city]

                weight = (
                    pheromone[current][city] ** alpha
                    * eta ** beta
                )

                weights.append(weight)

            # Select next city probabilistically
            next_city = random.choices(
                candidates, weights=weights, k=1
            )[0]

            route.append(next_city)
            unvisited.remove(next_city)

        # Return to starting city
        route.append(start)

        # Calculate total distance
        total_distance = 0

        for i in range(n):
            total_distance += distance[
                route[i]
            ][route[i + 1]]

        all_routes.append((route, total_distance))

        # Update best route
        if total_distance < best_distance:
            best_distance = total_distance
            best_route = route[:]

    # Pheromone evaporation
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - rho)

    # Pheromone deposit
    for route, length in all_routes:

        deposit = Q / length

        for i in range(n):
            a = route[i]
            b = route[i + 1]

            pheromone[a][b] += deposit
            pheromone[b][a] += deposit

# Display result
print("Best Route:",
      " -> ".join(str(city + 1) for city in best_route))

print("Shortest Distance:", round(best_distance, 2))
