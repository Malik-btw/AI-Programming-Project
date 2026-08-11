# find_route.py

`find_route.py` is a Python script that searches for a route between two locations in a graph or map-like structure.

## What it does
This script reads the available route data, explores possible connections, and returns a path from the start point to the target point if one exists.

## Features
- Finds a path between a start and a goal
- Works with graph-based route data
- Prints the resulting route or a message when no route exists

## Requirements
- Python 3.8+
- No external dependencies are required unless the script is extended

## Usage
Run the script from the project directory:

```bash
python find_route.py <start> <goal>
```

If your implementation expects a different input format, adjust the command accordingly.

## Example
```bash
python find_route.py A B
```

## Notes
- Make sure the input data matches the format expected by the script.
- If the script uses a different argument structure, update the example above to reflect it.

also, i have zero clue how certain part of my code works, what i started with was:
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

as a test i ran this and got the expected output which was the printed "graph" function, however afterwards, i had alot of trouble

finding another function that did exactly that i wanted to do but this is a learning jouney and my first month on

linux mint. 