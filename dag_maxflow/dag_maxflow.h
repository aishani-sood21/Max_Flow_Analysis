#ifndef DAG_MAXFLOW_H
#define DAG_MAXFLOW_H

#include "../common/max_flow_base.h"
#include <queue>
#include <functional>
#include <algorithm>

// Maximum Flow on DAG using topological sort
class MaxFlowDAG : public MaxFlowBase {
private:
    vector<int> topoOrder;
    vector<int> dist;
    
    void topologicalSort() {
        vector<int> inDegree(n, 0);
        for (int u = 0; u < n; u++) {
            for (auto& e : graph[u]) {
                if (e.cap > 0) {
                    inDegree[e.to]++;
                }
            }
        }
        
        queue<int> q;
        for (int i = 0; i < n; i++) {
            if (inDegree[i] == 0) {
                q.push(i);
            }
        }
        
        topoOrder.clear();
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            topoOrder.push_back(u);
            
            for (auto& e : graph[u]) {
                if (e.cap > 0 && --inDegree[e.to] == 0) {
                    q.push(e.to);
                }
            }
        }
    }
    
public:
    MaxFlowDAG(int n) : MaxFlowBase(n), dist(n) {}
    
    int computeMaxFlow(int source, int sink) override {
        topologicalSort();
        
        dist.assign(n, 0);
        dist[source] = INF;
        
        // Process vertices in topological order
        for (int u : topoOrder) {
            if (dist[u] == 0 && u != source) continue;
            
            for (auto& e : graph[u]) {
                if (e.cap > e.flow) {
                    int bottleneck = min(dist[u], e.cap - e.flow);
                    if (dist[e.to] < bottleneck) {
                        dist[e.to] = bottleneck;
                    }
                }
            }
        }
        
        // Backtrack to find actual flow
        int maxFlow = dist[sink];
        if (maxFlow == 0) return 0;
        
        // Push flow backwards from sink to source
        vector<bool> visited(n, false);
        function<int(int, int)> pushFlow = [&](int u, int minCap) -> int {
            if (u == source) return minCap;
            if (visited[u]) return 0;
            visited[u] = true;
            
            for (auto& e : graph[u]) {
                if (graph[e.to][e.rev].cap > graph[e.to][e.rev].flow) {
                    int pushed = pushFlow(e.to, min(minCap, graph[e.to][e.rev].cap - graph[e.to][e.rev].flow));
                    if (pushed > 0) {
                        graph[e.to][e.rev].flow += pushed;
                        e.flow -= pushed;
                        return pushed;
                    }
                }
            }
            return 0;
        };
        
        int totalFlow = 0;
        while (true) {
            visited.assign(n, false);
            int flow = pushFlow(sink, INF);
            if (flow == 0) break;
            totalFlow += flow;
        }
        
        return totalFlow;
    }
};

#endif // DAG_MAXFLOW_H
