
import random
import math

# Objective function
def fitness(x):
    return x * x

# Generate Levy flight step using Mantegna's algorithm
def levy_flight(beta=1.5):

    sigma = (
        math.gamma(1 + beta) *
        math.sin(math.pi * beta / 2) /
        (math.gamma((1 + beta) / 2) *
         beta * 2 ** ((beta - 1) / 2))
    ) ** (1 / beta)

    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)

    return u / (abs(v) ** (1 / beta))

# Parameters
num_nests = 10
iterations = 100
pa = 0.25
alpha = 0.01

lower_bound = -10
upper_bound = 10

random.seed(42)

# Initialize nests randomly
nests = [
    random.uniform(lower_bound, upper_bound)
    for _ in range(num_nests)
]

# Cuckoo Search
for iteration in range(iterations):

    # Generate new solutions using Levy flight
    for i in range(num_nests):

        step = levy_flight()
        new_solution = nests[i] + alpha * step

        # Keep solution within bounds
        new_solution = max(
            lower_bound,
            min(upper_bound, new_solution)
        )

        # Select a random nest
        j = random.randrange(num_nests)

        # Replace if new solution is better
        if fitness(new_solution) < fitness(nests[j]):
            nests[j] = new_solution

    # Abandon worst nests
    num_abandoned = max(1, int(pa * num_nests))

    worst_nests = sorted(
        range(num_nests),
        key=lambda i: fitness(nests[i]),
        reverse=True
    )[:num_abandoned]

    # Generate new random nests
    for i in worst_nests:
        nests[i] = random.uniform(
            lower_bound, upper_bound
        )

# Find best nest
best = min(nests, key=fitness)

# Display result
print("Best Solution:", best)
print("Minimum Fitness:", fitness(best))
