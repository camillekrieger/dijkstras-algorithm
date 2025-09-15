from priority_queues import HeapPQ, ArrayPQ

def find_shortest_path_with_heap(
        graph: dict[int, dict[int, float]],
        source: int,
        target: int
) -> tuple[list[int], float]:
    """
    Find the shortest (least-cost) path from `source` to `target` in `graph`
    using the heap-based algorithm.

    Return:
        - the list of nodes (including `source` and `target`)
        - the cost of the path
    """
    dist = {}
    prev = {}
    for v in graph:
        dist[v] = float('inf')
        prev[v] = None
    dist[source] = 0
    H = HeapPQ()
    H.makequeue(graph.keys(), dist)
    while len(H.Q) > 0:
        u = H.deletemin()
        for i in graph[u]:
            if dist[i] > (dist[u] + graph[u][i]):
                dist[i] = dist[u] + graph[u][i]
                prev[i] = u
                H.decreasekey(i, dist[i])
    final_nodes = []
    curr = target
    while curr != source:
        final_nodes.append(curr)
        curr = prev[curr]
    final_nodes.append(source)
    return final_nodes[::-1], dist[target]


def find_shortest_path_with_array(
        graph: dict[int, dict[int, float]],
        source: int,
        target: int
) -> tuple[list[int], float]:
    """
    Find the shortest (least-cost) path from `source` to `target` in `graph`
    using the array-based (linear lookup) algorithm.

    Return:
        - the list of nodes (including `source` and `target`)
        - the cost of the path
    """
    dist = {}
    prev = {}
    for v in graph:
        dist[v] = float('inf')
        prev[v] = None
    dist[source] = 0
    H = ArrayPQ()
    H.makequeue(graph.keys(), dist)
    while len(H.Q) > 0:
        u = H.deletemin()
        for i in graph[u]:
            if dist[i] > (dist[u] + graph[u][i]):
                dist[i] = dist[u] + graph[u][i]
                prev[i] = u
                H.decreasekey(i, dist[i])
    final_nodes = []
    curr = target
    while curr != source:
        final_nodes.append(curr)
        curr = prev[curr]
    final_nodes.append(source)
    return final_nodes[::-1], dist[target]