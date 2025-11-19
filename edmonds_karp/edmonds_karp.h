#ifndef EDMONDS_KARP_H
#define EDMONDS_KARP_H

#include "../common/max_flow_base.h"
#include <queue>
#include <algorithm>

// Edmonds-Karp Algorithm (BFS-based Ford-Fulkerson)
class EdmondsKarp : public MaxFlowBase {
private:
    bool bfs(int source, int sink, vector<int>& parent) {
        parent.assign(n, -1);
        parent[source] = source;
        queue<pair<int, int>> q;
        q.push({source, INF});
        
        while (!q.empty()) {
            int u = q.front().first;
            int flow = q.front().second;
            q.pop();
            
            for (auto& e : graph[u]) {
                if (parent[e.to] == -1 && e.cap > e.flow) {
                    parent[e.to] = u;
                    int newFlow = min(flow, e.cap - e.flow);
                    if (e.to == sink) {
                        return true;
                    }
                    q.push({e.to, newFlow});
                }
            }
        }
        return false;
    }
    
public:
    EdmondsKarp(int n) : MaxFlowBase(n) {}
    
    int computeMaxFlow(int source, int sink) override {
        int maxFlow = 0;
        vector<int> parent(n);
        
        while (bfs(source, sink, parent)) {
            // Find minimum capacity along the path
            int pathFlow = INF;
            for (int v = sink; v != source; v = parent[v]) {
                int u = parent[v];
                for (auto& e : graph[u]) {
                    if (e.to == v) {
                        pathFlow = min(pathFlow, e.cap - e.flow);
                        break;
                    }
                }
            }
            
            // Update flows along the path
            for (int v = sink; v != source; v = parent[v]) {
                int u = parent[v];
                for (auto& e : graph[u]) {
                    if (e.to == v) {
                        e.flow += pathFlow;
                        graph[v][e.rev].flow -= pathFlow;
                        break;
                    }
                }
            }
            
            maxFlow += pathFlow;
        }
        
        return maxFlow;
    }
};

#endif // EDMONDS_KARP_H
