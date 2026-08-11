def load_map(filename):
    graph = {}

    with open(filename, "r") as map_file:
        for line in map_file:
            line = line.strip()

            if line == "END OF INPUT":
                break

            if not line:
                continue

            city1, city2, distance = line.split()
            distance = int(distance)

            if city1 not in graph:
                graph[city1] = []

            if city2 not in graph:
                graph[city2] = []

            graph[city1].append((city2, distance))
            graph[city2].append((city1, distance))

    return graph

graph = load_map("input1.txt")
print(graph)

