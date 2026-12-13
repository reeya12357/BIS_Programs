
import random

# Subjects and available time slots
subjects = ["Maths", "DBMS", "OS", "CN"]
slots = ["9AM", "11AM", "2PM"]

# Students enrolled in each subject
students = {
    "Maths": [1, 2, 3],
    "DBMS": [1, 4],
    "OS": [2, 3, 4],
    "CN": [1, 3]
}

POP_SIZE = 10
GENERATIONS = 50
MUTATION_RATE = 0.1

# Generate a random timetable
def create_timetable():
    return [random.randrange(len(slots)) for _ in subjects]

# Calculate clashes
def fitness(chromosome):
    clashes = 0

    for i in range(len(subjects)):
        for j in range(i + 1, len(subjects)):
            if chromosome[i] == chromosome[j]:
                common = set(students[subjects[i]]) & set(students[subjects[j]])
                clashes += len(common)

    return 1 / (1 + clashes)

# Selection
def selection(population):
    a, b = random.sample(population, 2)
    return max(a, b, key=fitness)

# Crossover
def crossover(p1, p2):
    point = random.randint(1, len(subjects) - 1)
    return p1[:point] + p2[point:]

# Mutation
def mutation(child):
    if random.random() < MUTATION_RATE:
        i = random.randrange(len(subjects))
        child[i] = random.randrange(len(slots))
    return child

# Genetic Algorithm
population = [create_timetable() for _ in range(POP_SIZE)]

for generation in range(GENERATIONS):
    new_population = []

    while len(new_population) < POP_SIZE:
        p1 = selection(population)
        p2 = selection(population)

        child = crossover(p1, p2)
        child = mutation(child)

        new_population.append(child)

    population = new_population

best = max(population, key=fitness)

print("Optimized Examination Timetable:")
for i in range(len(subjects)):
    print(subjects[i], ":", slots[best[i]])

print("Fitness:", fitness(best))
