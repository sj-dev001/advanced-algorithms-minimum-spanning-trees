# Minimum Spanning Tree Cable Layout

This project models an office network as a weighted graph and computes a Minimum Spanning Tree (MST) so all computers are connected with the lowest possible cable cost and no cycles.

## Features

- Represents computers as vertices and cable options as weighted edges
- Computes an MST using either:
  - Kruskal's algorithm with Union-Find
  - Prim's algorithm with a min-heap
- Supports a built-in sample network
- Supports custom user input for vertices and edges
- Prints:
  - The selected connections
  - The total network cost

## Requirements

- Python 3.10 or newer

## How to Run

```bash
python3 main.py
```

## Input Flow

When the program starts, you can:

1. Choose the sample network or enter a custom network
2. Choose Kruskal or Prim
3. If you select Prim, optionally choose the starting computer

### Custom Graph Format

- Enter computer names separated by commas
- Enter each edge as:

```text
source destination cost
```

Example:

```text
A B 7
```

Press Enter on an empty line when you are done.

## Example

For the sample graph, the program will compute the MST and show the chosen edges with the total cost.

## Notes

- Kruskal's algorithm rejects edges that would create cycles.
- Prim's algorithm tracks visited vertices to avoid loops.
- If the graph is disconnected, the program reports that an MST cannot be formed.
