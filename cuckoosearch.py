
import random
import math

def fitness(x):
    return x * x

def levy_flight(x):
    step = random.gauss(0, 1)
    new_x = x + step
    new_x = max(-10, min(10, new_x))
    return new_x

def replace_nest(nests):
    index = random.randrange(len(nests))
    old_x = nests[index]

    new_x = levy_flight(old_x)

    if fitness(new_x) < fitness(old_x):
        nests[index] = new_x

    return nests

def abandon_nests(nests, pa):
    for i in range(len(nests)):
        if random.random() < pa:
            nests[i] = random.uniform(-10, 10)

    return nests

n = 5
pa = 0.25
iterations = 100

nests = [random.uniform(-10, 10) for i in range(n)]

for i in range(iterations):
    nests = replace_nest(nests)
    nests = abandon_nests(nests, pa)

best = min(nests, key=fitness)

print("Best solution:", best)
print("Minimum fitness:", fitness(best))
