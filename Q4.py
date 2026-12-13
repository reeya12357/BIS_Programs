
import random
import math

# Objective function
def fitness(x):
    return x ** 2

# Generate Levy flight step using Mantegna's method
def levy_flight():
    beta = 1.5

    sigma = (
        math.gamma(1 + beta) * math.sin(math.pi * beta / 2)
        / (
            math.gamma((1 + beta) / 2)
            * beta * 2 ** ((beta - 1) / 2)
        )
    ) ** (1 / beta)

    u = random.gauss(0, sigma)
    v = random.gauss(0, 1)

    return u / (abs(v) ** (1 / beta))

# Parameters
NESTS = 10
ITERATIONS = 100
PA = 0.25
ALPHA = 0.01

# Initialize nests
nests = [random.uniform(-10, 10) for _ in range(NESTS)]

best = min(nests, key=fitness)

for iteration in range(ITERATIONS):

    # Generate new solutions using Levy flight
    for i in range(NESTS):

        new_solution = nests[i] + ALPHA * levy_flight()
        new_solution = max(-10, min(10, new_solution))

        j = random.randrange(NESTS)

        if fitness(new_solution) < fitness(nests[j]):
            nests[j] = new_solution

    # Abandon worst nests
    count = int(PA * NESTS)

    worst = sorted(nests, key=fitness, reverse=True)

    for i in range(count):
        old = worst[i]
        index = nests.index(old)
        nests[index] = random.uniform(-10, 10)

    # Update best solution
    current_best = min(nests, key=fitness)

    if fitness(current_best) < fitness(best):
        best = current_best

print("Best Solution:", round(best, 6))
print("Minimum Fitness:", round(fitness(best), 8))
