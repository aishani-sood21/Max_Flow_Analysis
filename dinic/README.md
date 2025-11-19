# Dinic's Algorithm

## Algorithm Overview
An advanced flow algorithm using **level graphs** and **blocking flows** to achieve superior performance for most practical cases.

## Key Features
- **Time Complexity**: O(V²E)
- **Special Cases**: 
  - Unit capacity: O(E√V) - excellent for bipartite matching
  - √E-balanced graphs: O(E^(3/2))
- **Space Complexity**: O(V + E)
- **Optimal for**: General purpose, dense graphs, bipartite matching

## How It Works
1. **Build Level Graph**: Use BFS to assign levels to vertices based on distance from source
2. **Find Blocking Flow**: Use DFS to push flow until no more augmenting paths exist in current level graph
3. **Repeat**: Rebuild level graph and find blocking flow until sink is unreachable

## Compilation
```bash
cd dinic
g++ -std=c++17 -O2 -Wall main.cpp -o dinic
./dinic
```

## Advantages
- Much faster than Edmonds-Karp in practice
- Optimal for many real-world graphs
- Especially efficient for bipartite matching
- Gold standard for most applications

## Use Cases
- General purpose maximum flow
- Bipartite matching (job assignment, marriage problem)
- Network routing with multiple paths
- Resource allocation in complex networks
