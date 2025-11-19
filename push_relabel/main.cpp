#include <iostream>
#include <chrono>
#include <iomanip>
#include "push_relabel.h" // Includes max_flow_base.h

using namespace std;
using namespace chrono;

int main() {
    // 1. Read Graph Dimensions
    int V, E;
    cin >> V >> E;

    // 2. Read Source and Sink
    int source, sink;
    cin >> source >> sink;

    // 3. Create the graph instance
    PushRelabel pr_graph(V); 

    // 4. Read all edges and add them
    for (int i = 0; i < E; ++i) {
        int u, v, cap;
        cin >> u >> v >> cap;
        pr_graph.addEdge(u, v, cap);
    }

    // 5. Run the algorithm and time it
    auto start = high_resolution_clock::now();
    int maxFlow = pr_graph.computeMaxFlow(source, sink);
    auto end = high_resolution_clock::now();
    auto duration = duration_cast<microseconds>(end - start).count();

    // 6. Print the results
    // We print metrics to cerr (standard error)
    cerr << "Algorithm: Push-Relabel" << endl;
    cerr << "Nodes: " << V << ", Edges: " << E << endl;
    cerr << "Execution Time: " << duration << " microseconds" << endl;
    
    // Print the final max flow value to cout (standard output)
    cout << "Maximum Flow: " << maxFlow << endl;

    return 0;
}

