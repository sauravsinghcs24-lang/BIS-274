
import numpy as np
import matplotlib.pyplot as plt

# Objective function (Sphere Function)
def fitness(x):
    return np.sum(x ** 2)


# 1. Initialize parameters
population = 20
dimensions = 2
Max_iter = 5

lower_bound = -10
upper_bound = 10

# 2. Initialize population of wolves randomly
wolves = np.random.uniform(
    lower_bound, upper_bound,
    (population, dimensions)
)

# 3. Evaluate fitness and identify Alpha, Beta, Delta
alpha = np.zeros(dimensions)
beta = np.zeros(dimensions)
delta = np.zeros(dimensions)

alpha_score = float("inf")
beta_score = float("inf")
delta_score = float("inf")

convergence = []
print("NAME: Saurav Singh")
print("USN:1BF24CS274")

# 4. Main loop
for iteration in range(Max_iter):

    # Evaluate fitness of each wolf
    for i in range(population):

        score = fitness(wolves[i])

        # Identify Alpha
        if score < alpha_score:
            delta_score = beta_score
            delta = beta.copy()

            beta_score = alpha_score
            beta = alpha.copy()

            alpha_score = score
            alpha = wolves[i].copy()

        # Identify Beta
        elif score < beta_score:
            delta_score = beta_score
            delta = beta.copy()

            beta_score = score
            beta = wolves[i].copy()

        # Identify Delta
        elif score < delta_score:
            delta_score = score
            delta = wolves[i].copy()

    # 5. Update parameter a from 2 to 0
    a = 2 - iteration * (2 / Max_iter)

    # 6. Update positions of wolves
    for i in range(population):

        # Generate random numbers
        r1 = np.random.rand(dimensions)
        r2 = np.random.rand(dimensions)

        # Calculate coefficient vectors
        A1 = 2 * a * r1 - a
        C1 = 2 * r2

        r1 = np.random.rand(dimensions)
        r2 = np.random.rand(dimensions)

        A2 = 2 * a * r1 - a
        C2 = 2 * r2

        r1 = np.random.rand(dimensions)
        r2 = np.random.rand(dimensions)

        A3 = 2 * a * r1 - a
        C3 = 2 * r2

        # Calculate distances
        D_alpha = np.abs(C1 * alpha - wolves[i])
        D_beta = np.abs(C2 * beta - wolves[i])
        D_delta = np.abs(C3 * delta - wolves[i])

        # Update wolf positions
        X1 = alpha - A1 * D_alpha
        X2 = beta - A2 * D_beta
        X3 = delta - A3 * D_delta

        # Calculate new position
        wolves[i] = (X1 + X2 + X3) / 3

        # Handle boundary constraints
        wolves[i] = np.clip(
            wolves[i], lower_bound, upper_bound
        )

    # Store best fitness
    convergence.append(alpha_score)

    print("Iteration:", iteration + 1,
          "Best Fitness:", alpha_score)

# 7. Return Alpha wolf as best solution
print("\nBest Solution:", alpha)
print("Best Fitness:", alpha_score)

# 8. Plot convergence curve
plt.plot(convergence)
plt.xlabel("Iterations")
plt.ylabel("Best Fitness")
plt.title("Grey Wolf Optimizer Convergence")
plt.grid()
plt.show()
