
from concurrent.futures import ThreadPoolExecutor

# Noisy grayscale image
image = [
    [52, 55, 53, 250, 54],
    [50, 52, 180, 55, 53],
    [51, 54, 52, 56, 55],
    [53, 240, 54, 52, 50],
    [52, 53, 55, 54, 51]
]

ROWS = len(image)
COLS = len(image[0])
ITERATIONS = 5
LAMBDA = 0.5

# Get neighboring pixel values
def get_neighbors(img, r, c):
    values = []

    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            nr, nc = r + dr, c + dc

            if (0 <= nr < ROWS and
                0 <= nc < COLS and
                (dr != 0 or dc != 0)):
                values.append(img[nr][nc])

    return values

# Calculate updated pixel
def update_pixel(args):
    r, c, old_image = args

    neighbors = get_neighbors(old_image, r, c)

    if not neighbors:
        return old_image[r][c]

    # Local neighborhood average
    avg = sum(neighbors) / len(neighbors)

    # Combine original and neighborhood information
    new_value = (
        old_image[r][c] + LAMBDA * avg
    ) / (1 + LAMBDA)

    return round(max(0, min(255, new_value)))

# Parallel cellular updates
for iteration in range(ITERATIONS):

    old_image = [row[:] for row in image]

    tasks = [
        (r, c, old_image)
        for r in range(ROWS)
        for c in range(COLS)
    ]

    with ThreadPoolExecutor() as executor:
        results = list(executor.map(update_pixel, tasks))

    # Construct updated image
    image = [
        results[r * COLS:(r + 1) * COLS]
        for r in range(ROWS)
    ]

print("Denoised Image:")
for row in image:
    print(row)
