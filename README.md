# FlowMax - Maximum Flow Algorithms

A comprehensive C++ implementation of four fundamental maximum flow algorithms with real-world case study applications.

## 📚 Algorithms Implemented

### 1. **Maximum Flow on DAG** [`dag_maxflow/`]
- **Time Complexity**: O(V + E)
- **Best for**: Directed Acyclic Graphs
- Uses topological sorting for optimal performance
- Application: Project scheduling, dependency graphs

### 2. **Edmonds-Karp Algorithm** [`edmonds_karp/`]
- **Time Complexity**: O(VE²)
- **Best for**: General flow networks
- BFS-based Ford-Fulkerson implementation
- Application: Network routing, bipartite matching

### 3. **Dinic's Algorithm** [`dinic/`]
- **Time Complexity**: O(V²E), O(E√V) for unit capacity
- **Best for**: General purpose, dense graphs
- Uses level graphs and blocking flows
- Application: Most practical problems

### 4. **Push-Relabel (FIFO)** [`push_relabel/`]
- **Time Complexity**: O(V³)
- **Best for**: Dense graphs, parallel implementations
- Uses preflow and local operations
- Application: Large-scale networks

## 🎯 Case Studies with Edmonds-Karp

### Case Study 1: Network Bandwidth Optimization [`case_studies/network_bandwidth/`]
**Problem**: Maximize data throughput in a data center network
- Server → Routers → Switches → Clients
- Identifies bottlenecks in network infrastructure
- Provides capacity planning recommendations

### Case Study 2: Supply Chain Distribution [`case_studies/supply_chain/`]
**Problem**: Optimize product delivery from factory to stores
- Factory → Distribution Centers → Warehouses → Stores
- Multi-tier logistics optimization
- Inventory planning and capacity analysis

### Case Study 3: Airline Crew Scheduling [`case_studies/crew_scheduling/`]
**Problem**: Assign pilots to flights (bipartite matching)
- Pilots with qualifications matched to flights
- Regulatory compliance considerations
- Optimal crew utilization

## 📁 Project Structure

```
FlowMax/
├── common/
│   └── max_flow_base.h          # Base classes for all algorithms
├── dag_maxflow/
│   ├── dag_maxflow.h            # DAG algorithm header
│   ├── main.cpp                 # Test cases
│   └── README.md
├── edmonds_karp/
│   ├── edmonds_karp.h           # Edmonds-Karp header
│   ├── main.cpp                 # Test cases
│   └── README.md
├── dinic/
│   ├── dinic.h                  # Dinic's algorithm header
│   ├── main.cpp                 # Test cases
│   └── README.md
├── push_relabel/
│   ├── push_relabel.h           # Push-Relabel header
│   ├── main.cpp                 # Test cases
│   └── README.md
├── case_studies/
│   ├── network_bandwidth/
│   │   ├── main.cpp             # Network optimization
│   │   └── README.md
│   ├── supply_chain/
│   │   ├── main.cpp             # Supply chain case
│   │   └── README.md
│   └── crew_scheduling/
│       ├── main.cpp             # Crew scheduling case
│       └── README.md
├── Makefile                      # Build system
└── README.md                     # This file
```


## 🛠️ Building the Project

### Prerequisites
- C++ compiler with C++17 support (g++, clang++)
- Make utility

### Quick Start

```bash
# Build everything
make all

# Build only algorithms
make algorithms

# Build only case studies
make case_studies

# Run all algorithm tests
make run_all

# Run all case studies
make run_case_studies

# Run everything
make test

# Clean binaries
make clean

# Show help
make help
```

### Individual Builds

```bash
# Build specific algorithm
cd dag_maxflow && g++ -std=c++17 -O2 main.cpp -o dag_maxflow
cd edmonds_karp && g++ -std=c++17 -O2 main.cpp -o edmonds_karp
cd dinic && g++ -std=c++17 -O2 main.cpp -o dinic
cd push_relabel && g++ -std=c++17 -O2 main.cpp -o push_relabel

# Build specific case study
cd case_studies/network_bandwidth && g++ -std=c++17 -O2 -I../.. main.cpp -o network_bandwidth
cd case_studies/supply_chain && g++ -std=c++17 -O2 -I../.. main.cpp -o supply_chain
cd case_studies/crew_scheduling && g++ -std=c++17 -O2 -I../.. main.cpp -o crew_scheduling
```

## 🚀 Running the Programs

### Algorithm Tests

```bash
# Run individual algorithms
./dag_maxflow/dag_maxflow
./edmonds_karp/edmonds_karp
./dinic/dinic
./push_relabel/push_relabel
```

### Case Studies

```bash
# Run individual case studies
./case_studies/network_bandwidth/network_bandwidth
./case_studies/supply_chain/supply_chain
./case_studies/crew_scheduling/crew_scheduling
```

## 📊 Algorithm Comparison

| Algorithm | Time Complexity | Space | Best For |
|-----------|----------------|-------|----------|
| DAG MaxFlow | O(V + E) | O(V) | Acyclic graphs |
| Edmonds-Karp | O(VE²) | O(V+E) | Small/medium graphs |
| Dinic's | O(V²E) | O(V+E) | General purpose |
| Push-Relabel | O(V³) | O(V+E) | Dense graphs |

### When to Use Each Algorithm

#### DAG MaxFlow
✅ Graph is guaranteed to be acyclic  
✅ Project scheduling (PERT/CPM)  
✅ Dependency resolution  
❌ Contains cycles

#### Edmonds-Karp
✅ Learning and understanding flow algorithms  
✅ Small to medium graphs (V < 1000)  
✅ Easy to debug and modify  
❌ Large-scale applications

#### Dinic's Algorithm
✅ General purpose solution  
✅ Bipartite matching  
✅ Dense graphs with many edges  
✅ **Recommended default choice**

#### Push-Relabel
✅ Very dense graphs  
✅ Parallel/distributed computing  
✅ Real-time applications  
❌ Complex implementation

## 💡 Real-World Applications

### Network Flow Problems
- **Computer Networks**: Bandwidth optimization, routing
- **Transportation**: Traffic flow, logistics optimization
- **Telecommunications**: Call routing, capacity planning

### Matching Problems
- **Job Assignment**: Workers to tasks
- **Sports Scheduling**: Teams to time slots
- **Course Registration**: Students to classes

### Resource Allocation
- **Project Management**: Task dependencies, critical path
- **Manufacturing**: Production scheduling
- **Healthcare**: Staff scheduling, resource allocation

### Image Processing
- **Image Segmentation**: Foreground/background separation
- **Computer Vision**: Object detection
- **Medical Imaging**: Tumor identification

## 📖 Educational Value

This project demonstrates:
1. **Algorithm Design**: Different approaches to the same problem
2. **Complexity Analysis**: Trade-offs between time and space
3. **Real-World Applications**: Practical problem solving
4. **Software Engineering**: Clean code organization and documentation

## 🔧 Technical Features

- **Object-Oriented Design**: Clean inheritance hierarchy
- **Template-Ready**: Easy to extend with new algorithms
- **Well-Documented**: Comprehensive comments and README files
- **Performance Metrics**: Built-in timing and analysis
- **Modular Structure**: Each algorithm in separate directory

## 📝 Course Project Information

**Course**: Algorithm Analysis and Design  
**Topic**: Maximum Flow Algorithms Implementation  
**Semester**: 3  

### Algorithms Covered
1. Maximum Flow on DAG (Topological Sort Based)
2. Edmonds-Karp (BFS-based Ford-Fulkerson)
3. Dinic's Algorithm (Level Graph & Blocking Flow)
4. Push-Relabel (FIFO Variant with Preflow)

### Case Studies
1. Network Bandwidth Optimization (Data Centers)
2. Supply Chain Distribution (Logistics)
3. Airline Crew Scheduling (Bipartite Matching)

## 📚 References

1. **Cormen et al.** - *Introduction to Algorithms* (3rd Edition)
   - Chapter 26: Maximum Flow

2. **Kleinberg & Tardos** - *Algorithm Design*
   - Chapter 7: Network Flow

3. **Ahuja, Magnanti & Orlin** - *Network Flows*
   - Comprehensive treatment of flow algorithms

4. **Goldberg & Tarjan** (1988) - "A New Approach to the Maximum-Flow Problem"
   - Push-Relabel algorithm

5. **Dinic** (1970) - "Algorithm for Solution of Maximum Flow Problem"
   - Original Dinic's algorithm paper

## 🎓 Learning Outcomes

After exploring this project, you will understand:
- ✅ Different approaches to maximum flow problems
- ✅ Time-space complexity trade-offs
- ✅ When to use which algorithm
- ✅ How to model real-world problems as flow networks
- ✅ Implementation of advanced graph algorithms in C++

---

**Note**: Each algorithm directory contains its own README with detailed explanations, pseudocode, and usage examples. Each case study includes comprehensive problem analysis and business insights.


## Usage Example

```cpp
#include "max_flow.h"

int main() {
    int n = 6;  // number of vertices
    int source = 0, sink = 5;
    
    // Create Dinic's algorithm instance
    Dinic dinic(n);
    
    // Add edges (from, to, capacity)
    dinic.addEdge(0, 1, 16);
    dinic.addEdge(0, 2, 13);
    dinic.addEdge(1, 3, 12);
    dinic.addEdge(2, 4, 14);
    dinic.addEdge(3, 5, 20);
    dinic.addEdge(4, 5, 4);
    
    // Compute maximum flow
    int maxFlow = dinic.computeMaxFlow(source, sink);
    
    cout << "Maximum Flow: " << maxFlow << endl;
    
    return 0;
}
```

## Test Cases Included

### Test Case 1: Simple Flow Network
- 6 vertices with various capacities
- Tests all three general algorithms (Edmonds-Karp, Dinic's, Push-Relabel)
- Compares performance

### Test Case 2: DAG Flow Network
- 5 vertices forming a DAG
- Tests DAG-specific algorithm
- Compares with Dinic's algorithm

### Test Case 3: Bipartite Matching
- Maximum matching problem for job assignment
- 4 people, 4 jobs
- Demonstrates practical application

### Test Case 4: Larger Network
- 10 vertices with multiple paths
- Stress tests all algorithms
- Performance comparison

## Real-World Applications

1. **Network Routing** - Finding maximum data throughput in computer networks
2. **Transportation** - Optimizing traffic flow in road networks
3. **Bipartite Matching** - Job assignment, marriage matching problems
4. **Image Segmentation** - Computer vision and medical imaging
5. **Project Selection** - Resource allocation and scheduling
6. **Supply Chain** - Optimizing distribution networks
7. **Circulation Problems** - Pipeline networks, electrical circuits

## Algorithm Comparison

| Algorithm | Time Complexity | Space | Best Use Case |
|-----------|----------------|-------|---------------|
| DAG MaxFlow | O(V + E) | O(V) | Acyclic graphs only |
| Edmonds-Karp | O(VE²) | O(V+E) | Small, sparse graphs |
| Dinic's | O(V²E) | O(V+E) | General purpose |
| Push-Relabel | O(V³) | O(V+E) | Dense graphs |

## Features

- **Object-Oriented Design**: Clean inheritance hierarchy with base `MaxFlow` class
- **Generic Implementation**: Works with any graph structure
- **Performance Metrics**: Built-in timing for performance comparison
- **Well-Documented**: Comprehensive comments and documentation
- **Test Suite**: Multiple test cases covering different scenarios
- **Modular**: Easy to extend with new algorithms

## Implementation Details

### Edge Representation
```cpp
struct Edge {
    int to;      // destination vertex
    int rev;     // reverse edge index
    int cap;     // capacity
    int flow;    // current flow
};
```

### Graph Representation
- Adjacency list representation using `vector<vector<Edge>>`
- Each edge stores reverse edge index for efficient flow updates
- Support for residual graph operations

## Performance Notes

1. **DAG MaxFlow**: Fastest for acyclic graphs due to linear time complexity
2. **Dinic's Algorithm**: Generally fastest for most practical cases
3. **Edmonds-Karp**: Good for small graphs, easier to understand
4. **Push-Relabel**: Excellent for dense graphs and parallel implementations

## Author
Algorithm Analysis and Design Course Project

## License
Educational purposes - Feel free to use and modify

## References
1. Cormen, T. H., et al. "Introduction to Algorithms" (3rd ed.)
2. Kleinberg, J., & Tardos, E. "Algorithm Design"
3. Network Flow Theory and Applications