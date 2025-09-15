import argparse
import math
import random
from math import inf
from time import time
import pandas as pd

from plotting import plot_points, draw_path, circle_point, title, show_plot, plot_weights
from network_routing import find_shortest_path_with_array, find_shortest_path_with_heap


def rand1to1():
    return (random.random() - 0.5) * 2  # -1 to 1


def dist(p1, p2, noise):
    if noise == -1:
        return random.random()

    raw_dist = math.dist(p1, p2)

    return max(0.0, raw_dist + random.normalvariate(mu=0, sigma=noise))


def generate_graph(seed, size, density, noise) -> tuple[
    list[tuple[float, float]],   # The positions
    dict[int, dict[int, float]]  # The graph
]:
    random.seed(seed)

    positions = [
        (rand1to1(), rand1to1())
        for _ in range(size)
    ]

    edges_per_node = int(round((size - 1) * density))

    weights = {}
    for source in range(size):
        weights[source] = {}
        for target in random.sample(range(size), edges_per_node):
            weights[source][target] = dist(positions[source], positions[target], noise)

    return positions, weights


def main(seed: int, size: int, density: float, noise: float, source: int, target: int):
    start = time()
    positions, weights = generate_graph(seed, size, density, noise)
    end = time()

    num_edges = sum(len(edges) for edges in weights.values())

    start = time()
    path, cost = find_shortest_path_with_heap(weights, source, target)
    end = time()
    heap_time = end - start

    start = time()
    path, cost = find_shortest_path_with_array(weights, source, target)
    end = time()
    array_time = end - start

    print(f'{size} Done')

    return num_edges, heap_time, array_time

df = pd.DataFrame(columns=['n', 'density', '# edges', '"heap" time', '"linear" time'])

for n in [(1000, 0.01), (5000, 0.002), (10000, 0.001), (50000, 0.0002), (100000, 0.0001)]:
    num_edges, heap_time, array_time = main(312, n[0], n[1], 0.02, 2, 9)
    df = df._append({'n': n[0], 'density': n[1], '# edges': num_edges, '"heap" time': heap_time, '"linear" time': array_time}, ignore_index=True)

print()
print(df)
print()