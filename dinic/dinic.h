#ifndef DINIC_H
#define DINIC_H

#include "../common/max_flow_base.h"
#include <queue>
#include <algorithm>

// Dinic's Algorithm
class Dinic : public MaxFlowBase {
private:
    vector<int> level;
    vector<int> iter;
    
    bool bfs(int source, int sink) {
        level.assign(n, -1);
        level[source] = 0;
        queue<int> q;
        q.push(source);
        
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            
            for (auto& e : graph[u]) {
                if (level[e.to] < 0 && e.cap > e.flow) {
                    level[e.to] = level[u] + 1;
                    q.push(e.to);
                }
            }
        }
        
        return level[sink] >= 0;
    }
    
    int dfs(int u, int sink, int pushed) {
        if (u == sink || pushed == 0) {
            return pushed;
        }
        
        for (int& cid = iter[u]; cid < (int)graph[u].size(); cid++) {
            Edge& e = graph[u][cid];
            
            if (level[u] + 1 != level[e.to] || e.cap <= e.flow) {
                continue;
            }
            
            int tr = dfs(e.to, sink, min(pushed, e.cap - e.flow));
            if (tr > 0) {
                e.flow += tr;
                graph[e.to][e.rev].flow -= tr;
                return tr;
            }
        }
        
        return 0;
    }
    
public:
    Dinic(int n) : MaxFlowBase(n), level(n), iter(n) {}
    
    int computeMaxFlow(int source, int sink) override {
        int maxFlow = 0;
        
        while (bfs(source, sink)) {
            iter.assign(n, 0);
            while (int pushed = dfs(source, sink, INF)) {
                maxFlow += pushed;
            }
        }
        
        return maxFlow;
    }
};

#endif // DINIC_H
