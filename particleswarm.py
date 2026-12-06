
import random

def fitness(x):
    return x * x

def update_velocity(x, v, pbest, gbest):
    w = 0.5
    c1 = 2
    c2 = 2

    r1 = random.random()
    r2 = random.random()

    new_v = (w * v) + (c1 * r1 * (pbest - x)) + (c2 * r2 * (gbest - x))

    return new_v

def update_position(x, v):
    new_x = x + v

    new_x = max(0, min(10, new_x))

    return new_x

n = 5

positions = [random.uniform(0, 10) for i in range(n)]
velocities = [random.uniform(-1, 1) for i in range(n)]

pbest = positions[:]
pbest_fitness = [fitness(x) for x in positions]

best_index = pbest_fitness.index(max(pbest_fitness))
gbest = pbest[best_index]

for iteration in range(50):

    for i in range(n):

        velocities[i] = update_velocity(
            positions[i], velocities[i], pbest[i], gbest
        )

        positions[i] = update_position(
            positions[i], velocities[i]
        )

        current_fitness = fitness(positions[i])

        if current_fitness > pbest_fitness[i]:
            pbest[i] = positions[i]
            pbest_fitness[i] = current_fitness

        if current_fitness > fitness(gbest):
            gbest = positions[i]

print("Best position:", gbest)
print("Maximum fitness:", fitness(gbest))
