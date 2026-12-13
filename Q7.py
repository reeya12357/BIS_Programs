
import random

# Gene expression dataset
# Each row represents one patient
# Last value: 0 = Healthy, 1 = Disease

data = [
    [1, 2, 3, 5, 4, 6, 0],
    [2, 1, 4, 6, 5, 4, 0],
    [1, 3, 2, 4, 6, 5, 0],
    [2, 2, 3, 5, 3, 6, 0],
    [3, 1, 2, 6, 4, 5, 0],
    [1, 2, 4, 5, 5, 4, 0],
    [8, 7, 8, 5, 4, 6, 1],
    [9, 8, 7, 6, 5, 4, 1],
    [8, 9, 9, 4, 6, 5, 1],
    [7, 8, 8, 5, 3, 6, 1],
    [9, 7, 8, 6, 4, 5, 1],
    [8, 8, 9, 5, 5, 4, 1]
]

train = data[:8]
test = data[8:]

GENES = 6
POP_SIZE = 10
GENERATIONS = 30
MUTATION_RATE = 0.1

# Gene expression: select genes using binary chromosome
def gene_expression(chromosome):
    selected = [i for i in range(GENES) if chromosome[i] == 1]

    if not selected:
        selected = [0]

    return selected

# Train a simple nearest-centroid classifier
def predict(sample, selected, training_data):
    centroids = {}

    for label in [0, 1]:
        group = [row for row in training_data if row[-1] == label]

        centroids[label] = [
            sum(row[g] for row in group) / len(group)
            for g in selected
        ]

    distances = {}

    for label in [0, 1]:
        distances[label] = sum(
            (sample[g] - centroids[label][i]) ** 2
            for i, g in enumerate(selected)
        )

    return min(distances, key=distances.get)

# Calculate fitness using classification accuracy
def fitness(chromosome):
    selected = gene_expression(chromosome)
    correct = 0

    for row in train:
        prediction = predict(row, selected, train)

        if prediction == row[-1]:
            correct += 1

    accuracy = correct / len(train)

    # Small penalty for selecting too many genes
    penalty = 0.01 * len(selected) / GENES

    return accuracy - penalty

# Initialize random population
population = [
    [random.randint(0, 1) for _ in range(GENES)]
    for _ in range(POP_SIZE)
]

best = None

for generation in range(GENERATIONS):

    # Selection
    population.sort(key=fitness, reverse=True)

    if best is None or fitness(population[0]) > fitness(best):
        best = population[0][:]

    new_population = [best[:]]

    while len(new_population) < POP_SIZE:

        p1 = random.choice(population[:5])
        p2 = random.choice(population[:5])

        # Crossover
        point = random.randint(1, GENES - 1)

        child = p1[:point] + p2[point:]

        # Mutation
        for i in range(GENES):
            if random.random() < MUTATION_RATE:
                child[i] = 1 - child[i]

        new_population.append(child)

    population = new_population

# Best selected genes
selected = gene_expression(best)

print("Selected Genes:", [g + 1 for g in selected])
print("Training Fitness:", round(fitness(best), 3))

# Test disease prediction
print("\nDisease Prediction:")

correct = 0

for row in test:
    prediction = predict(row, selected, train)

    actual = "Disease" if row[-1] == 1 else "Healthy"
    predicted = "Disease" if prediction == 1 else "Healthy"

    print("Actual:", actual, "| Predicted:", predicted)

    if prediction == row[-1]:
        correct += 1

accuracy = correct / len(test) * 100

print("Test Accuracy:", round(accuracy, 2), "%")
