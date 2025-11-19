# Maximum Flow on DAG

## Algorithm Overview
A specialized maximum flow algorithm for **Directed Acyclic Graphs (DAGs)** that exploits the topological ordering property to achieve optimal O(V + E) time complexity.

## Key Features
- **Time Complexity**: O(V + E)
- **Space Complexity**: O(V)
- **Optimal for**: Acyclic graphs, project scheduling, dependency graphs

## How It Works
1. **Topological Sort**: Orders vertices so that for every edge (u,v), u comes before v
2. **Forward Pass**: Processes vertices in topological order, computing maximum possible flow
3. **Backward Pass**: Pushes actual flow from sink to source

## Compilation
```bash
cd dag_maxflow
g++ -std=c++17 -O2 -Wall main.cpp -o dag_maxflow
./dag_maxflow
```

## Use Cases
- Project scheduling (PERT/CPM networks)
- Task dependency graphs
- Resource allocation in workflows
- Any problem with natural ordering and no cycles
