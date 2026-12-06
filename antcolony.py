import random
import math

cities = [(0, 0), (2, 0), (2, 2), (0, 2)]

def calculate_distance(city1, city2):
    return math.sqrt(
        (city2[0] - city1[0])**2 +
        (city2[1] - city1[1])**2
    )

def create_distance_matrix(cities):
    n = len(cities)
    distances = [[0] * n for i in range(n)]

    for i in range(n):
        for j in range(n):
            distances[i][j] = calculate_distance(
                cities[i], cities[j]
            )

    return distances

def choose_next_city(current, unvisited, pheromone, distances):
    probabilities = []

    for city in unvisited:
        p = pheromone[current][city] ** 1
        h = (1 / distances[current][city]) ** 2
        probabilities.append(p * h)

    total = sum(probabilities)
    probabilities = [p / total for p in probabilities]

    return random.choices(
        unvisited, weights=probabilities
    )[0]

def construct_route(pheromone, distances):
    n = len(distances)

    start = random.randint(0, n - 1)
    route = [start]

    unvisited = list(range(n))
    unvisited.remove(start)

    while unvisited:
        current = route[-1]

        next_city = choose_next_city(
            current, unvisited, pheromone, distances
        )

        route.append(next_city)
        unvisited.remove(next_city)

    route.append(start)

    return route

def route_length(route, distances):
    total = 0

    for i in range(len(route) - 1):
        total += distances[route[i]][route[i + 1]]

    return total

def update_pheromone(pheromone, all_routes, all_lengths):
    n = len(pheromone)

    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= 0.8

    for route, length in zip(all_routes, all_lengths):
        deposit = 100 / length

        for i in range(len(route) - 1):
            a = route[i]
            b = route[i + 1]

            pheromone[a][b] += deposit
            pheromone[b][a] += deposit

distances = create_distance_matrix(cities)

n = len(cities)
ants = 5
iterations = 50

pheromone = [[1.0] * n for i in range(n)]

best_route = None
best_length = float('inf')

for iteration in range(iterations):

    all_routes = []
    all_lengths = []

    for ant in range(ants):

        route = construct_route(pheromone, distances)
        length = route_length(route, distances)

        all_routes.append(route)
        all_lengths.append(length)

        if length < best_length:
            best_length = length
            best_route = route[:]

    update_pheromone(pheromone, all_routes, all_lengths)

print("Best Route:", best_route)
print("Shortest Distance:", best_length)
