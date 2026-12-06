
import random

def fitness(x):
    return x * x

def find_leaders(wolves):
    sorted_wolves = sorted(wolves, key=fitness)

    alpha = sorted_wolves[0]
    beta = sorted_wolves[1]
    delta = sorted_wolves[2]

    return alpha, beta, delta

def update_position(x, alpha, beta, delta, a):

    A1 = 2 * a * random.random() - a
    C1 = 2 * random.random()
    D_alpha = abs(C1 * alpha - x)
    X1 = alpha - A1 * D_alpha

    A2 = 2 * a * random.random() - a
    C2 = 2 * random.random()
    D_beta = abs(C2 * beta - x)
    X2 = beta - A2 * D_beta

    A3 = 2 * a * random.random() - a
    C3 = 2 * random.random()
    D_delta = abs(C3 * delta - x)
    X3 = delta - A3 * D_delta

    new_x = (X1 + X2 + X3) / 3

    return new_x

n = 5
iterations = 50

wolves = [random.uniform(-10, 10) for i in range(n)]

for iteration in range(iterations):

    alpha, beta, delta = find_leaders(wolves)

    a = 2 - iteration * (2 / iterations)

    new_wolves = []

    for wolf in wolves:
        new_x = update_position(wolf, alpha, beta, delta, a)
        new_x = max(-10, min(10, new_x))
        new_wolves.append(new_x)

    wolves = new_wolves

best = min(wolves, key=fitness)

print("Best solution:", best)
print("Minimum fitness:", fitness(best))
