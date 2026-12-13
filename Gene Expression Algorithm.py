
import random

# Objective function
def fitness(x):
    return x ** 2

# Gene expression: binary chromosome to real value
def gene_expression(chromosome):
    decimal = int(chromosome, 2)
    x = -10 + (decimal / 1023) * 20
    return x

# Initialize parameters
POP_SIZE = 10
GENS = 100
CROSSOVER_RATE = 0.8
MUTATION_RATE = 0.01
GENE_LENGTH = 10

# Generate initial population
population = [
    ''.join(random.choice('01') for _ in range(GENE_LENGTH))
    for _ in range(POP_SIZE)
]

# Tournament selection
def selection(population):
    a, b = random.sample(population, 2)

    x1 = gene_expression(a)
    x2 = gene_expression(b)

    if fitness(x1) < fitness(x2):
        return a
    return b

# Single-point crossover
def crossover(p1, p2):
    if random.random() < CROSSOVER_RATE:
        point = random.randint(1, GENE_LENGTH - 1)

        child1 = p1[:point] + p2[point:]
        child2 = p2[:point] + p1[point:]

        return child1, child2

    return p1, p2

# Mutation
def mutation(chromosome):
    genes = list(chromosome)

    for i in range(GENE_LENGTH):
        if random.random() < MUTATION_RATE:
            genes[i] = '1' if genes[i] == '0' else '0'

    return ''.join(genes)

# Main GEA process
best_chromosome = None
best_fitness = float('inf')

for generation in range(GENS):

    new_population = []

    while len(new_population) < POP_SIZE:

        # Selection
        p1 = selection(population)
        p2 = selection(population)

        # Crossover
        child1, child2 = crossover(p1, p2)

        # Mutation
        child1 = mutation(child1)
        child2 = mutation(child2)

        new_population.extend([child1, child2])

    population = new_population[:POP_SIZE]

    # Gene expression and fitness evaluation
    for chromosome in population:
        x = gene_expression(chromosome)
        current_fitness = fitness(x)

        if current_fitness < best_fitness:
            best_fitness = current_fitness
            best_chromosome = chromosome

# Display result
best_x = gene_expression(best_chromosome)

print("Best Solution (x):", round(best_x, 4))
print("Minimum Fitness:", round(best_fitness, 6))
