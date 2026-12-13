
import random
from concurrent.futures import ThreadPoolExecutor

# Objective function
def fitness(x):
    return x * x

# Parameters
num_cells = 10
iterations = 100

lower_bound = -10
upper_bound = 10

random.seed(42)

# Initialize cells randomly
cells = [
    random.uniform(lower_bound, upper_bound)
    for _ in range(num_cells)
]

# Store global best
global_best = min(cells, key=fitness)

# Function to update one cell
def update_cell(args):

    i, r, old_cells = args

    # Identify neighboring cells (circular grid)
    neighbors = [
        (i - 1) % num_cells,
        i,
        (i + 1) % num_cells
    ]

    # Find best neighboring cell
    best_neighbor = min(
        neighbors,
        key=lambda j: fitness(old_cells[j])
    )

    # Update position
    new_position = (
        old_cells[i]
        + r * (old_cells[best_neighbor] - old_cells[i])
    )

    # Keep position within bounds
    return max(
        lower_bound,
        min(upper_bound, new_position)
    )

# Parallel Cellular Algorithm
for iteration in range(iterations):

    old_cells = cells[:]

    # Generate random values
    random_values = [
        random.random() for _ in range(num_cells)
    ]

    # Prepare tasks
    tasks = [
        (i, random_values[i], old_cells)
        for i in range(num_cells)
    ]

    # Update cells concurrently
    with ThreadPoolExecutor(max_workers=num_cells) as executor:
        cells = list(executor.map(update_cell, tasks))

    # Update global best
    current_best = min(cells, key=fitness)

    if fitness(current_best) < fitness(global_best):
        global_best = current_best

# Display result
print("Best Solution:", global_best)
print("Minimum Fitness:", fitness(global_best))
