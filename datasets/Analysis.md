# Empirical Analysis & Testbed Rationale

This document outlines the strategy behind our dataset generation and benchmarking process. The goal of this testbed is to empirically validate the theoretical time complexities of the implemented algorithms and demonstrate their behavior under various structural conditions.

---

## 1. Why Weight Magnitude Does Not Matter
A common misconception is that larger edge capacities (e.g., 1,000,000) make these algorithms slower than small capacities (e.g., 10). **This is false for the algorithms in this project.**

### The Theory: Strongly Polynomial Time
The algorithms we implemented (Edmonds-Karp, Dinic's, Push-Relabel) are **Strongly Polynomial**. Their running time depends on the **number of vertices ($V$)** and **edges ($E$)**, not on the value of the flow ($f$) or capacities ($C$).

* **Edmonds-Karp**: Uses BFS to find the *shortest* path (fewest edges). A path of 5 edges takes the same BFS work whether the capacity is 1 or 1,000,000.
* **Dinic's**: Builds a Level Graph based on distance from the source. This structure is identical regardless of capacity values.
* **Push-Relabel**: Uses height functions bound by $2V$.

**Note:** This is in contrast to the naive *Ford-Fulkerson (DFS)* algorithm, which is *Weakly Polynomial* ($O(E \cdot f)$) and *would* get slower with larger weights. Since we use BFS (Edmonds-Karp), we avoid this issue.

---

## 2. The "Unit Capacity" Special Case
If weight magnitude doesn't matter, why do we test "Unit Weights"?

**Crucial Distinction:**
* **Magnitude**: The size of the number (10 vs 1,000,000). **Irrelevant.**
* **Structure**: Whether *every single edge* has a capacity of 1. **Highly Relevant.**

When **every** capacity is exactly 1 (Unit Network), **Dinic's Algorithm** mathematically transforms. It can find blocking flows in $O(E)$ time instead of $O(VE)$ because edges are "saturated" instantly (they are either 0 or 1, never partially full).

* **General Dinic**: $O(V^2 E)$
* **Unit Network Dinic**: $O(E\sqrt{V})$

**Test Hypothesis:** `COMPARE_weights_unit.txt` will run significantly faster on Dinic's algorithm compared to `COMPARE_weights_large.txt`, even though the graph structure is identical.

---

## 3. Test Case Breakdown & Hypotheses

We generated 5 specific sets of data to target the theoretical limits of each algorithm.

### Set 1: The Density Effect (Sparse vs. Dense)
* **Files**: `COMPARE_density_sparse.txt`, `COMPARE_density_dense.txt`
* **Logic**:
    * **Sparse ($E \approx V$)**: Favors **Edmonds-Karp**. Its $O(VE^2)$ complexity is manageable when $E$ is small.
    * **Dense ($E \approx V^2$)**: Crushes **Edmonds-Karp**. As $E$ grows, $E^2$ explodes. **Push-Relabel** ($O(V^3)$) and **Dinic** ($O(V^2E)$) should remain stable.
* **Hypothesis**: Edmonds-Karp will degrade massively on the dense graph, while Push-Relabel will overtake it.

### Set 2: The Acyclic Advantage
* **Files**: `COMPARE_acyclic_huge.txt`
* **Logic**: A Directed Acyclic Graph (DAG) allows for a linear-time solution using Topological Sort.
* **Hypothesis**:
    * **DAG MaxFlow**: Instant execution ($O(V+E)$).
    * **General Algos**: Much slower ($O(VE^2)$, etc.) because they blindly assume cycles might exist and build complex residual graphs.

### Set 3: Scalability Stress Test
* **Files**: `SCALE_500.txt` ... `SCALE_5000.txt`
* **Logic**: By keeping density constant (Sparse) and increasing $V$, we can plot the growth curve of each algorithm.
* **Hypothesis**: This will produce the "performance curves" for our final report, visually demonstrating the difference between $O(V^2)$ and $O(V^3)$ growth.

### Set 4: Real-World Simulation (Grid & Bipartite)
* **Files**: `SPECIAL_grid_image.txt`, `SPECIAL_bipartite_matching.txt`
* **Logic**:
    * **Grid**: Simulates the **Image Segmentation** case study (pixels connected to neighbors). Regular structure often behaves differently than random graphs.
    * **Bipartite**: Simulates the **Airline Scheduling** case study. This structure (two disjoint sets) is the ideal use case for Dinic's Algorithm ($O(E\sqrt{V})$ behavior).

---

## 4. Summary of Theoretical Complexities

| Algorithm | General Graph | Unit Network | Acyclic Graph (DAG) |
| :--- | :--- | :--- | :--- |
| **DAG MaxFlow** | *Invalid* | *Invalid* | **$O(V + E)$** (Linear) |
| **Edmonds-Karp** | $O(VE^2)$ | $O(VE)$ | $O(VE^2)$ |
| **Dinic's** | $O(V^2 E)$ | **$O(E\sqrt{V})$** | $O(V^2 E)$ |
| **Push-Relabel** | $O(V^3)$ | $O(V^3)$ | $O(V^3)$ |
