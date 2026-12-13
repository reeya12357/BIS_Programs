
import random

# Processing times of 5 jobs on 3 machines
jobs = [
    [3, 2, 4],
    [2, 5, 3],
    [4, 3, 2],
    [2, 4, 5],
    [3, 3, 3]
]

N = len(jobs)
WOLVES = 10
ITERATIONS = 50

# Convert wolf position into job sequence
def decode(position):
    return sorted(range(N), key=lambda i: position[i])

# Calculate production makespan
def makespan(position):
    sequence = decode(position)

    machine_time = [0, 0, 0]

    for job in sequence:
        for m in range(3):
            if m == 0:
                machine_time[m] += jobs[job][m]
            else:
                machine_time[m] = max(
                    machine_time[m],
                    machine_time[m-1]
                ) + jobs[job][m]

    return machine_time[-1]

# Initialize wolves
wolves = [
    [random.random() for _ in range(N)]
    for _ in range(WOLVES)
]

for iteration in range(ITERATIONS):

    # Sort wolves by fitness
    wolves.sort(key=makespan)

    alpha = wolves[0][:]
    beta = wolves[1][:]
    delta = wolves[2][:]

    a = 2 - 2 * iteration / ITERATIONS

    new_wolves = []

    for wolf in wolves:
        new_position = []

        for j in range(N):
            r1, r2 = random.random(), random.random()
            A1 = 2 * a * r1 - a
            C1 = 2 * r2
            D_alpha = abs(C1 * alpha[j] - wolf[j])
            X1 = alpha[j] - A1 * D_alpha

            r1, r2 = random.random(), random.random()
            A2 = 2 * a * r1 - a
            C2 = 2 * r2
            D_beta = abs(C2 * beta[j] - wolf[j])
            X2 = beta[j] - A2 * D_beta

            r1, r2 = random.random(), random.random()
            A3 = 2 * a * r1 - a
            C3 = 2 * r2
            D_delta = abs(C3 * delta[j] - wolf[j])
            X3 = delta[j] - A3 * D_delta

            new_position.append((X1 + X2 + X3) / 3)

        new_wolves.append(new_position)

    wolves = new_wolves

# Find best production schedule
best = min(wolves, key=makespan)
sequence = decode(best)

print("Best Job Sequence:", [j + 1 for j in sequence])
print("Minimum Makespan:", makespan(best))
