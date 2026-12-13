
import random

# Fitness function
def fitness(x):
    return x * x

# Convert binary chromosome to decimal
def decode(chromosome):
    return int("".join(map(str, chromosome)), 2)

# Parameters
population_size = 6
generations = 20
crossover_rate = 0.8
mutation_rate = 0.1
chromosome_length = 5

# Generate initial population
population = [
    [random.randint(0, 1) for _ in range(chromosome_length)]
    for _ in range(population_size)
]

# Genetic Algorithm
for generation in range(generations):

    # Evaluate fitness
    scores = [fitness(decode(c)) for c in population]

    # Store best chromosome
    best = population[scores.index(max(scores))][:]

    new_population = [best]  # Elitism

    while len(new_population) < population_size:

        # Tournament Selection
        def select_parent():
            candidates = random.sample(
                population, 2
            )
            return max(candidates, key=lambda c: fitness(decode(c)))

        parent1 = select_parent()
        parent2 = select_parent()

        child1 = parent1[:]
        child2 = parent2[:]

        # Crossover
        if random.random() < crossover_rate:
            point = random.randint(1, chromosome_length - 1)

            child1 = parent1[:point] + parent2[point:]
            child2 = parent2[:point] + parent1[point:]

        # Mutation
        for child in [child1, child2]:
            for i in range(chromosome_length):
                if random.random() < mutation_rate:
                    child[i] = 1 - child[i]

        new_population.append(child1)

        if len(new_population) < population_size:
            new_population.append(child2)

    population = new_population

# Find best solution
best = max(population, key=lambda c: fitness(decode(c)))

x = decode(best)

print("Best Solution:", x)
print("Maximum Fitness:", fitness(x))
