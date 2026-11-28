
import numpy as np
import matplotlib.pyplot as plt
import math

# 1. Objective Function
# Minimize f(x) = x^2

def fitness(x):
    return np.sum(x ** 2)


# 2. Initialize Parameters
n = 20
Pa = 0.25
Max_t = 5
alpha = 0.01
dimensions = 2

lower_bound = -10
upper_bound = 10

lambda_value = 1.5

print("NAME: Saurav Singh")
print("USN:1BF24CS274")
# 3. Levy Flight Function
def levy_flight():

    sigma = (
        math.gamma(1 + lambda_value)
        * np.sin(np.pi * lambda_value / 2)
        /
        (
            math.gamma((1 + lambda_value) / 2)
            * lambda_value
            * 2 ** ((lambda_value - 1) / 2)
        )
    ) ** (1 / lambda_value)

    u = np.random.normal(0, sigma, dimensions)
    v = np.random.normal(0, 1, dimensions)

    step = u / (np.abs(v) ** (1 / lambda_value))

    return step


# 4. Initialize Host Nests
nests = np.random.uniform(
    lower_bound,
    upper_bound,
    (n, dimensions)
)

# Evaluate Initial Fitness
fitness_values = np.array([fitness(x) for x in nests])

best_fitness = float("inf")
best_nest = None

convergence = []


# 5. Main Algorithm
for t in range(Max_t):

    # Generate new solutions using Levy Flight
    for i in range(n):

        new_solution = nests[i] + alpha * levy_flight()

        # Boundary Handling
        new_solution = np.clip(
            new_solution,
            lower_bound,
            upper_bound
        )

        # Evaluate New Solution
        new_fitness = fitness(new_solution)

        # Select Random Nest
        j = np.random.randint(0, n)

        # Evaluate Selected Nest
        old_fitness = fitness(nests[j])

        # Compare and Replace
        if new_fitness < old_fitness:

            nests[j] = new_solution
            fitness_values[j] = new_fitness

    # Abandon Worst Nests
    number_abandoned = max(1, int(Pa * n))

    worst_indices = np.argsort(fitness_values)[-number_abandoned:]

    # Generate New Nests
    for j in worst_indices:

        nests[j] = np.random.uniform(
            lower_bound,
            upper_bound,
            dimensions
        )

        fitness_values[j] = fitness(nests[j])

    # Evaluate All Nests
    fitness_values = np.array([fitness(x) for x in nests])

    # Find Best Nest
    best_index = np.argmin(fitness_values)

    if fitness_values[best_index] < best_fitness:

        best_fitness = fitness_values[best_index]
        best_nest = nests[best_index].copy()

    # Store Best Fitness
    convergence.append(best_fitness)

    print(
        "Iteration:", t + 1,
        "Best Fitness:", best_fitness
    )


# 6. Display Best Solution
print("\nBest Nest:", best_nest)
print("Best Fitness:", best_fitness)


# 7. Plot Convergence Curve
plt.plot(convergence)

plt.xlabel("Iterations")
plt.ylabel("Best Fitness")
plt.title("Cuckoo Search Algorithm")

plt.grid()
plt.show()
