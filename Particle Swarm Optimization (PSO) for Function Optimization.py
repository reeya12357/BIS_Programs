
import random

# Objective function
def fitness(x):
    return x * x

# Parameters
num_particles = 10
iterations = 100

w = 0.7
c1 = 1.5
c2 = 1.5

lower_bound = -10
upper_bound = 10

random.seed(42)

# Initialize particle positions and velocities
positions = [
    random.uniform(lower_bound, upper_bound)
    for _ in range(num_particles)
]

velocities = [
    random.uniform(-1, 1)
    for _ in range(num_particles)
]

# Initialize personal best
pbest = positions[:]
pbest_fitness = [fitness(x) for x in positions]

# Initialize global best
best_index = pbest_fitness.index(min(pbest_fitness))
gbest = pbest[best_index]

# PSO iterations
for iteration in range(iterations):

    for i in range(num_particles):

        r1 = random.random()
        r2 = random.random()

        # Update velocity
        velocities[i] = (
            w * velocities[i]
            + c1 * r1 * (pbest[i] - positions[i])
            + c2 * r2 * (gbest - positions[i])
        )

        # Update position
        positions[i] += velocities[i]

        # Keep position within bounds
        positions[i] = max(
            lower_bound,
            min(upper_bound, positions[i])
        )

        # Evaluate new fitness
        current_fitness = fitness(positions[i])

        # Update personal best
        if current_fitness < pbest_fitness[i]:
            pbest[i] = positions[i]
            pbest_fitness[i] = current_fitness

        # Update global best
        if current_fitness < fitness(gbest):
            gbest = positions[i]

# Display result
print("Best Position:", gbest)
print("Minimum Fitness:", fitness(gbest))
