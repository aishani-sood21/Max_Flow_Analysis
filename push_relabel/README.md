# Push-Relabel Algorithm (FIFO Variant)

## Algorithm Overview
A fundamentally different approach using the concept of **preflow** and **local operations** (push and relabel) instead of augmenting paths.

## Key Features
- **Time Complexity**: O(V³) for FIFO variant
- **Space Complexity**: O(V + E)
- **Optimal for**: Dense graphs, parallel implementations

## Key Concepts

### Preflow
Unlike traditional flow, preflow allows excess flow at vertices:
- `flow(e) ≤ capacity(e)` for all edges
- `flow_in(v) ≥ flow_out(v)` for all vertices except source

### Height Function
- Each vertex has a height (label)
- Flow can only be pushed from higher to lower vertices
- Maintains invariant: `h(u) ≤ h(v) + 1` for all residual edges (u,v)

## Operations

### Push
Move excess flow from u to v when:
- `excess(u) > 0`
- `residual(u,v) > 0`
- `h(u) = h(v) + 1`

### Relabel
Increase height of u when it has excess but can't push

## Compilation
```bash
cd push_relabel
g++ -std=c++17 -O2 -Wall main.cpp -o push_relabel
./push_relabel
```

## Advantages
- Efficient for dense graphs
- Better constant factors than Dinic's in some cases
- Amenable to parallel implementation
- Can use sophisticated heuristics

## Use Cases
- Dense network optimization
- Real-time applications
- Parallel/distributed computing
- Large-scale network analysis
