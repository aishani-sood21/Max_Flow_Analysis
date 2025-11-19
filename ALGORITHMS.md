# Algorithm Explanations

## Table of Contents
1. [Maximum Flow on DAG](#maximum-flow-on-dag)
2. [Edmonds-Karp Algorithm](#edmonds-karp-algorithm)
3. [Dinic's Algorithm](#dinics-algorithm)
4. [Push-Relabel Algorithm](#push-relabel-algorithm)

---

## Maximum Flow on DAG

### Overview
A specialized maximum flow algorithm for Directed Acyclic Graphs (DAGs) that exploits the topological ordering property.

### Algorithm Steps
1. **Topological Sort**: Order vertices such that for every edge (u,v), u comes before v
2. **Forward Pass**: Process vertices in topological order, computing maximum possible flow
3. **Backward Pass**: Push actual flow from sink to source

### Key Properties
- **Uniqueness**: DAGs have at least one topological ordering
- **Efficiency**: No need for iterative augmentation
- **Optimality**: Achieves maximum flow in a single pass (after topological sort)

### Pseudocode
```
MaxFlowDAG(G, source, sink):
    topoOrder = TopologicalSort(G)
    
    // Initialize distances
    dist[source] = ∞
    for all v ≠ source: dist[v] = 0
    
    // Forward pass: compute maximum possible flow
    for each vertex u in topoOrder:
        for each edge (u,v) with capacity c:
            dist[v] = max(dist[v], min(dist[u], c))
    
    // Backward pass: push flow from sink to source
    return PushFlow(sink, source, dist[sink])
```

### Time Complexity
- **Topological Sort**: O(V + E)
- **Forward Pass**: O(V + E)
- **Backward Pass**: O(V + E)
- **Total**: O(V + E)

### When to Use
- Network is guaranteed to be acyclic
- Project scheduling (PERT/CPM networks)
- Dependency graphs
- Any problem with natural ordering

---

## Edmonds-Karp Algorithm

### Overview
An implementation of the Ford-Fulkerson method using BFS to find augmenting paths, guaranteeing polynomial time complexity.

### Algorithm Steps
1. **Initialize**: Set all flows to 0
2. **Find Path**: Use BFS to find shortest augmenting path from source to sink
3. **Augment**: Find minimum capacity along the path (bottleneck)
4. **Update**: Update flows and residual capacities
5. **Repeat**: Continue until no augmenting path exists

### Key Insight
Using BFS ensures that paths are shortest (in terms of number of edges), which guarantees termination in O(VE) iterations.

### Pseudocode
```
EdmondsKarp(G, source, sink):
    maxFlow = 0
    
    while BFS finds path P from source to sink:
        // Find bottleneck capacity
        bottleneck = min{capacity(e) - flow(e) : e in P}
        
        // Update flows along path
        for each edge e in P:
            flow(e) += bottleneck
            flow(reverse(e)) -= bottleneck
        
        maxFlow += bottleneck
    
    return maxFlow
```

### Time Complexity
- **BFS per iteration**: O(V + E)
- **Number of iterations**: O(VE)
- **Total**: O(VE²)

### Advantages
- Simple to implement
- Guaranteed polynomial time
- Works on any flow network
- Easy to understand and debug

### Disadvantages
- Slower than Dinic's for large graphs
- Not optimal for dense graphs

---

## Dinic's Algorithm

### Overview
An advanced flow algorithm using the concept of level graphs and blocking flows to achieve better performance.

### Algorithm Steps
1. **Build Level Graph**: Use BFS to assign levels to vertices
2. **Find Blocking Flow**: Use DFS to push flow until no more augmenting paths exist in current level graph
3. **Repeat**: Rebuild level graph and find blocking flow until sink is unreachable

### Key Concepts

#### Level Graph
- Vertices are partitioned into levels based on distance from source
- Only edges connecting consecutive levels are used
- Source is at level 0

#### Blocking Flow
- A flow where no path exists from source to sink using only non-saturated edges in the level graph
- Found using DFS with early termination

### Pseudocode
```
Dinic(G, source, sink):
    maxFlow = 0
    
    while BFS can build level graph:
        // Reset iteration pointers
        iter = [0] * V
        
        // Find blocking flow using DFS
        while flow = DFS(source, sink, ∞) > 0:
            maxFlow += flow
    
    return maxFlow

DFS(u, sink, pushed):
    if u == sink:
        return pushed
    
    for each edge (u,v) from iter[u]:
        if level[v] == level[u] + 1 and residual(u,v) > 0:
            flow = DFS(v, sink, min(pushed, residual(u,v)))
            if flow > 0:
                update flows and return flow
    
    return 0
```

### Time Complexity
- **Build level graph**: O(E)
- **Find blocking flow**: O(VE)
- **Number of phases**: O(V)
- **Total**: O(V²E)

### Special Cases
- **Unit capacity networks**: O(E√V) - excellent for bipartite matching
- **√E-balanced graphs**: O(E^(3/2))

### Advantages
- Much faster than Edmonds-Karp in practice
- Optimal for many real-world graphs
- Efficient for bipartite matching

---

## Push-Relabel Algorithm

### Overview
A fundamentally different approach using the concept of preflow and local operations (push and relabel).

### Key Concepts

#### Preflow
Unlike traditional flow, preflow allows excess flow at vertices (except source and sink):
- flow(e) ≤ capacity(e) for all edges
- flow_in(v) ≥ flow_out(v) for all vertices except source
- excess(v) = flow_in(v) - flow_out(v)

#### Height Function
- Each vertex has a height (label)
- Flow can only be pushed from higher to lower vertices
- Maintains invariant: h(u) ≤ h(v) + 1 for all residual edges (u,v)

### Operations

#### Push
Move excess flow from u to v when:
- excess(u) > 0
- residual(u,v) > 0
- h(u) = h(v) + 1

```
Push(u, v):
    flow = min(excess[u], residual(u,v))
    send flow units from u to v
    update excess[u] and excess[v]
```

#### Relabel
Increase height of u when it has excess but can't push:
```
Relabel(u):
    h[u] = 1 + min{h[v] : residual(u,v) > 0}
```

### Algorithm (FIFO Variant)
```
PushRelabel(G, source, sink):
    // Initialize
    h[source] = n
    excess[source] = ∞
    
    // Initial push from source
    for each edge (source, v):
        push all possible flow
    
    // FIFO queue of active vertices
    Q = {v : excess[v] > 0, v ≠ source, v ≠ sink}
    
    while Q is not empty:
        u = Q.dequeue()
        
        while excess[u] > 0:
            if can push from u:
                push from u to some v
                if v becomes active: Q.enqueue(v)
            else:
                relabel(u)
                Q.enqueue(u)
                break
    
    return excess[sink]
```

### Time Complexity
- **Generic**: O(V²E)
- **FIFO variant**: O(V³)
- **Highest label**: O(V²√E)
- **With gap heuristic**: O(VE + V² log(V²/E))

### Advantages
- Efficient for dense graphs
- Better constant factors than Dinic's in some cases
- Amenable to parallel implementation
- Can use sophisticated heuristics

### Disadvantages
- More complex to implement
- Higher space overhead
- Requires careful implementation for good performance

---

## Algorithm Comparison

### Performance Characteristics

| Algorithm | Time Complexity | Space | Best For | Typical Use |
|-----------|----------------|-------|----------|-------------|
| DAG MaxFlow | O(V + E) | O(V) | Acyclic graphs | Scheduling, dependencies |
| Edmonds-Karp | O(VE²) | O(V+E) | Small graphs | Learning, simple problems |
| Dinic's | O(V²E) | O(V+E) | General graphs | Most practical problems |
| Push-Relabel | O(V³) | O(V+E) | Dense graphs | Large dense networks |

### Practical Guidelines

1. **DAG MaxFlow**
   - Use when: Graph is definitely acyclic
   - Avoid when: Graph may have cycles

2. **Edmonds-Karp**
   - Use when: Learning the algorithm, debugging, small graphs (V < 100)
   - Avoid when: Large graphs or performance is critical

3. **Dinic's Algorithm**
   - Use when: General purpose solution needed, medium to large graphs
   - Best for: Bipartite matching, unit capacity networks
   - Gold standard for most applications

4. **Push-Relabel**
   - Use when: Dense graphs, need parallelization, real-time applications
   - With optimizations: Can outperform Dinic's on dense graphs
   - Requires: Careful implementation

### Implementation Considerations

1. **Edge Representation**
   - Store reverse edges for efficient updates
   - Use adjacency lists for sparse graphs
   - Consider adjacency matrices for dense graphs

2. **Numerical Issues**
   - Use integer arithmetic when possible
   - Be careful with floating-point capacities
   - Consider scaling for large capacities

3. **Optimizations**
   - Gap heuristic (Push-Relabel)
   - Dynamic trees (advanced)
   - Parallel processing (Push-Relabel)

---

## References

1. Cormen, T. H., Leiserson, C. E., Rivest, R. L., & Stein, C. (2009). *Introduction to Algorithms* (3rd ed.)

2. Kleinberg, J., & Tardos, É. (2005). *Algorithm Design*

3. Ahuja, R. K., Magnanti, T. L., & Orlin, J. B. (1993). *Network Flows: Theory, Algorithms, and Applications*

4. Goldberg, A. V., & Tarjan, R. E. (1988). A new approach to the maximum-flow problem. *Journal of the ACM, 35*(4), 921-940.

5. Dinic, E. A. (1970). Algorithm for solution of a problem of maximum flow in a network with power estimation. *Soviet Mathematics Doklady, 11*, 1277-1280.
