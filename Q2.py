
import random

# Sample validation error function
def fitness(position):
    learning_rate, neurons, batch_size = position

    error = (
        (learning_rate - 0.01) ** 2 * 1000
        + (neurons - 32) ** 2 * 0.001
        + (batch_size - 32) ** 2 * 0.0005
    )

    return error

# PSO parameters
NUM_PARTICLES = 10
ITERATIONS = 50
W = 0.7
C1 = 1.5
C2 = 1.5

# Initialize particles
particles = [
    [random.uniform(0.001, 0.1),
     random.uniform(8, 64),
     random.uniform(8, 64)]
    for _ in range(NUM_PARTICLES)
]

velocities = [[0, 0, 0] for _ in range(NUM_PARTICLES)]

pbest = [p[:] for p in particles]
gbest = min(pbest, key=fitness)[:]

# PSO iterations
for iteration in range(ITERATIONS):

    for i in range(NUM_PARTICLES):

        for j in range(3):
            r1 = random.random()
            r2 = random.random()

            velocities[i][j] = (
                W * velocities[i][j]
                + C1 * r1 * (pbest[i][j] - particles[i][j])
                + C2 * r2 * (gbest[j] - particles[i][j])
            )

            particles[i][j] += velocities[i][j]

        # Keep values within valid ranges
        particles[i][0] = max(0.001, min(0.1, particles[i][0]))
        particles[i][1] = max(8, min(64, particles[i][1]))
        particles[i][2] = max(8, min(64, particles[i][2]))

        if fitness(particles[i]) < fitness(pbest[i]):
            pbest[i] = particles[i][:]

        if fitness(pbest[i]) < fitness(gbest):
            gbest = pbest[i][:]

print("Best Learning Rate:", round(gbest[0], 4))
print("Best Hidden Neurons:", round(gbest[1]))
print("Best Batch Size:", round(gbest[2]))
print("Minimum Validation Error:", round(fitness(gbest), 6))
