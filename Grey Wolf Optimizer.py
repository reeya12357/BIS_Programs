
import random

# Objective function
def fitness(x):
    return x * x

# Parameters
num_wolves = 10
iterations = 100

lower_bound = -10
upper_bound = 10

random.seed(42)

# Initialize wolf positions
wolves = [
    random.uniform(lower_bound, upper_bound)
    for _ in range(num_wolves)
]

# Grey Wolf Optimization
for t in range(iterations):

    # Sort wolves based on fitness
    ranked = sorted(wolves, key=fitness)

    # Identify Alpha, Beta and Delta
    alpha = ranked[0]
    beta = ranked[1]
    delta = ranked[2]

    # Update control parameter
    a = 2 - (2 * t / iterations)

    new_wolves = []

    for x in wolves:

        positions = []

        # Calculate position using Alpha, Beta and Delta
        for leader in [alpha, beta, delta]:

            r1 = random.random()
            r2 = random.random()

            A = 2 * a * r1 - a
            C = 2 * r2

            D = abs(C * leader - x)

            new_position = leader - A * D

            positions.append(new_position)

        # Update wolf position
        new_x = sum(positions) / 3

        # Keep position within bounds
        new_x = max(lower_bound, min(upper_bound, new_x))

        new_wolves.append(new_x)

    wolves = new_wolves

# Find best wolf
best = min(wolves, key=fitness)

# Display result
print("Best Solution:", best)
print("Minimum Fitness:", fitness(best))
