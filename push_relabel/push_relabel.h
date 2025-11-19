#ifndef PUSH_RELABEL_H
#define PUSH_RELABEL_H

#include "../common/max_flow_base.h"
#include <queue>
#include <algorithm>

/**
 * Push-Relabel Algorithm (FIFO variant)
 * 
 * The Push-Relabel algorithm maintains a preflow (excess flow) at vertices
 * and uses local operations to push flow towards the sink.
 * 
 * Key concepts:
 * - Height labels: Each vertex has a height, source starts at n
 * - Excess flow: Flow that enters a vertex but hasn't left yet
 * - Push: Send flow from a vertex to a lower neighbor
 * - Relabel: Increase the height of a vertex when no push is possible
 * 
 * Time Complexity: O(V³)
 * Space Complexity: O(V + E)
 * 
 * Advantages:
 * - Works well with dense graphs
 * - Suitable for parallel implementation
 * - Good practical performance
 */
class PushRelabel : public MaxFlowBase {
private:
    vector<int> height;    // Height labels for vertices
    vector<int> excess;    // Excess flow at each vertex
    
    /**
     * Push operation: Send flow from vertex u along edge e
     * Precondition: excess[u] > 0 and height[u] = height[e.to] + 1
     */
    void push(int u, Edge& e) {
        int flow = min(excess[u], e.cap - e.flow);
        e.flow += flow;
        graph[e.to][e.rev].flow -= flow;
        excess[u] -= flow;
        excess[e.to] += flow;
    }
    
    /**
     * Relabel operation: Increase height of vertex u
     * Precondition: excess[u] > 0 and no admissible edges from u
     */
    void relabel(int u) {
        int minHeight = INF;
        for (auto& e : graph[u]) {
            if (e.cap > e.flow) {
                minHeight = min(minHeight, height[e.to]);
            }
        }
        if (minHeight < INF) {
            height[u] = minHeight + 1;
        }
    }
    
public:
    PushRelabel(int n) : MaxFlowBase(n), height(n), excess(n) {}
    
    int computeMaxFlow(int source, int sink) override {
        height.assign(n, 0);
        excess.assign(n, 0);
        
        height[source] = n;
        
        // Initial push from source - saturate all edges from source
        for (auto& e : graph[source]) {
            int flow = e.cap;
            e.flow += flow;
            graph[e.to][e.rev].flow -= flow;
            excess[e.to] += flow;
        }
        
        // FIFO queue for active vertices
        queue<int> activeVertices;
        vector<bool> inQueue(n, false);
        
        for (int i = 0; i < n; i++) {
            if (i != source && i != sink && excess[i] > 0) {
                activeVertices.push(i);
                inQueue[i] = true;
            }
        }
        
        while (!activeVertices.empty()) {
            int u = activeVertices.front();
            activeVertices.pop();
            inQueue[u] = false;
            
            while (excess[u] > 0) {
                bool pushed = false;
                
                for (auto& e : graph[u]) {
                    if (e.cap > e.flow && height[u] == height[e.to] + 1) {
                        push(u, e);
                        
                        if (e.to != source && e.to != sink && !inQueue[e.to] && excess[e.to] > 0) {
                            activeVertices.push(e.to);
                            inQueue[e.to] = true;
                        }
                        
                        if (excess[u] == 0) break;
                        pushed = true;
                    }
                }
                
                if (!pushed) {
                    relabel(u);
                    if (excess[u] > 0) {
                        activeVertices.push(u);
                        inQueue[u] = true;
                    }
                    break;
                }
            }
        }
        
        return excess[sink];
    }
};

#endif // PUSH_RELABEL_H
