# Edmonds-Karp Algorithm

## Algorithm Overview
An implementation of the **Ford-Fulkerson method** using BFS to find augmenting paths, guaranteeing polynomial time complexity.

## Key Features
- **Time Complexity**: O(VE²)
- **Space Complexity**: O(V + E)
- **Optimal for**: General flow networks, easy to understand and implement

## How It Works
1. **Initialize**: Set all flows to 0
2. **Find Path**: Use BFS to find shortest augmenting path from source to sink
3. **Augment**: Find minimum capacity along the path (bottleneck)
4. **Update**: Update flows and residual capacities
5. **Repeat**: Continue until no augmenting path exists

## Compilation
```bash
cd edmonds_karp
g++ -std=c++17 -O2 -Wall main.cpp -o edmonds_karp
./edmonds_karp
```

## Advantages
- Simple to implement
- Guaranteed polynomial time
- Works on any flow network
- Easy to understand and debug

## Use Cases
- Network routing optimization
- Bipartite matching problems
- Resource allocation
- Transportation networks
