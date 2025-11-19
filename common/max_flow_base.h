#ifndef MAX_FLOW_BASE_H
#define MAX_FLOW_BASE_H

#include <vector>
#include <limits>

using namespace std;

const int INF = numeric_limits<int>::max();

// Edge structure for flow networks
struct Edge {
    int to;    // destination vertex
    int rev;   // index of reverse edge in adjacency list of 'to'
    int cap;   // capacity
    int flow;  // current flow

    Edge(int t = 0, int r = 0, int c = 0) : to(t), rev(r), cap(c), flow(0) {}
};

// Base class for maximum flow algorithms
class MaxFlowBase {
protected:
    int n;  // number of vertices
    vector<vector<Edge>> graph;

public:
    MaxFlowBase(int n) : n(n), graph(n) {}

    void addEdge(int from, int to, int cap) {
        graph[from].push_back(Edge(to, (int)graph[to].size(), cap));
        graph[to].push_back(Edge(from, (int)graph[from].size() - 1, 0)); // reverse edge
    }

    virtual int computeMaxFlow(int source, int sink) = 0;

    void reset() {
        for (int i = 0; i < n; ++i) {
            for (auto &e : graph[i]) e.flow = 0;
        }
    }

    virtual ~MaxFlowBase() {}
};

#endif // MAX_FLOW_BASE_H
