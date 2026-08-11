import heapq
import sys
from itertools import count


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


def uniform_cost_search(graph, origin, destination):
    if origin == destination:
        return 0, [(origin, destination, 0)]

    priority_queue = []
    tie_breaker = count()

    # Each queue entry contains:
    # total distance, tie-breaker, current city,
    # cities visited in this route
    heapq.heappush(
        priority_queue,
        (0, next(tie_breaker), origin, [origin], [])
    )

    while priority_queue:
        total_distance, _, current_city, cities_in_route, route_steps = (
            heapq.heappop(priority_queue)
        )

        if current_city == destination:
            return total_distance, route_steps

        for neighbor, road_distance in graph.get(current_city, []):
            # Prevent cycles within this particular route
            if neighbor in cities_in_route:
                continue

            new_distance = total_distance + road_distance
            new_cities = cities_in_route + [neighbor]
            new_steps = route_steps + [
                (current_city, neighbor, road_distance)
            ]

            heapq.heappush(
                priority_queue,
                (
                    new_distance,
                    next(tie_breaker),
                    neighbor,
                    new_cities,
                    new_steps,
                ),
            )

    return None


def print_result(result):
    if result is None:
        print("distance: infinity")
        print("route:")
        print("none")
        return

    total_distance, route_steps = result

    print(f"distance: {total_distance} km")
    print("route:")

    if not route_steps:
        print("none")
        return

    for city1, city2, road_distance in route_steps:
        print(f"{city1} to {city2}, {road_distance} km")


def main():
    if len(sys.argv) != 4:
        print(
            "usage: python3 find_route.py "
            "input_filename origin_city destination_city"
        )
        return

    filename = sys.argv[1]
    origin = sys.argv[2]
    destination = sys.argv[3]

    graph = load_map(filename)
    result = uniform_cost_search(graph, origin, destination)
    print_result(result)


if __name__ == "__main__":
    main()