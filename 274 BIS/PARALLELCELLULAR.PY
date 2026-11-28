
import numpy as np
import matplotlib.pyplot as plt

# 1. Define objective function
def fitness(x):
    return x**2 - 4*x + 4


# 2. Initialize parameters
grid_size = 10
num_cells = 5

Max_iter = 5

# 3. Initialize population randomly
cells = np.random.uniform(-10, 10, (10, 10))

# Store best solution
best_solution = None
best_fitness = float("inf")

convergence = []
print("NAME: Saurav Singh")
print("USN:1BF24CS274")

# 4. Evaluate fitness of each cell
fitness_values = fitness(cells)


# 5. Main iteration
for iteration in range(Max_iter):

    # Create a new grid for simultaneous updates
    new_cells = cells.copy()

    # FOR each cell
    for i in range(grid_size):
        for j in range(grid_size):

            # Check 3x3 neighborhood
            neighbors = cells[
                max(0, i-1):min(grid_size, i+2),
                max(0, j-1):min(grid_size, j+2)
            ]

            # Find neighbor with best fitness
            neighbor_fitness = fitness(neighbors)

            best_index = np.unravel_index(
                np.argmin(neighbor_fitness),
                neighbor_fitness.shape
            )

            best_neighbor = neighbors[best_index]

            # Calculate average of neighbors
            Xnew = np.mean(neighbors)

            # Update cell using predefined rule
            # Select the best among current,
            # best neighbor and neighborhood average
            candidates = [
                cells[i, j],
                best_neighbor,
                Xnew
            ]

            new_cells[i, j] = min(
                candidates,
                key=fitness
            )

    # Update all cell states simultaneously
    cells = new_cells.copy()

    # Evaluate fitness of all cells
    fitness_values = fitness(cells)

    # Update best solution
    current_best_index = np.unravel_index(
        np.argmin(fitness_values),
        fitness_values.shape
    )

    current_best = cells[current_best_index]
    current_fitness = fitness(current_best)

    if current_fitness < best_fitness:
        best_fitness = current_fitness
        best_solution = current_best

    # Store convergence value
    convergence.append(best_fitness)

    print("Iteration:", iteration + 1,
          "Best Solution:", best_solution,
          "Best Fitness:", best_fitness)


# 6. Output best solution
print("\nBest Solution:", best_solution)
print("Best Fitness:", best_fitness)


# 7. Plot convergence curve
plt.plot(convergence)
plt.xlabel("Iterations")
plt.ylabel("Best Fitness")
plt.title("Parallel Cellular Algorithm")
plt.grid()
plt.show()
