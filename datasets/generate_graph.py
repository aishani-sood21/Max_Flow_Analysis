import sys
import random
import argparse
import math

def generate_graph(v, graph_type, min_capacity, max_capacity):
    edges = set()
    source = 0
    sink = v - 1

    # --- NEW: Grid Graph Logic ---
    if graph_type == 'grid':
        # Calculate grid dimensions (approx square)
        rows = int(math.sqrt(v))
        cols = v // rows
        
        # Adjust V to match grid size exactly (might lose a few nodes)
        real_v = rows * cols
        sink = real_v - 1
        
        # Connect neighbors (Right and Down)
        for r in range(rows):
            for c in range(cols):
                u = r * cols + c
                
                # Edge to Right neighbor
                if c + 1 < cols:
                    cap = random.randint(min_capacity, max_capacity)
                    edges.add((u, u + 1, cap))
                
                # Edge to Down neighbor
                if r + 1 < rows:
                    cap = random.randint(min_capacity, max_capacity)
                    edges.add((u, u + cols, cap))

    # --- NEW: Bipartite Graph Logic ---
    elif graph_type == 'bipartite':
        # Split nodes into Left (L) and Right (R) sets
        # Source (0) connects to all L
        # All R connect to Sink (v-1)
        # Edges go randomly from L -> R
        
        half = (v - 2) // 2
        left_nodes = range(1, half + 1)
        right_nodes = range(half + 1, v - 1)
        
        # Connect Source to Left
        for u in left_nodes:
            cap = random.randint(min_capacity, max_capacity)
            edges.add((source, u, cap))
            
        # Connect Right to Sink
        for w in right_nodes:
            cap = random.randint(min_capacity, max_capacity)
            edges.add((w, sink, cap))
            
        # Random edges from Left to Right (Density ~ 20%)
        for u in left_nodes:
            for w in right_nodes:
                if random.random() < 0.2: 
                    cap = random.randint(min_capacity, max_capacity)
                    edges.add((u, w, cap))

    # --- EXISTING LOGIC (Keep Sparse, Dense, Acyclic, etc.) ---
    elif graph_type == 'complete':
        for u in range(v):
            for w in range(v):
                if u == w: continue
                edges.add((u, w, random.randint(min_capacity, max_capacity)))
    
    elif graph_type == 'acyclic':
        for i in range(v - 1):
            edges.add((i, i + 1, random.randint(min_capacity, max_capacity)))
        e_target = v * 2
        while len(edges) < e_target:
            u, w = random.randint(0, v-2), random.randint(0, v-1)
            if u < w: edges.add((u, w, random.randint(min_capacity, max_capacity)))

    else: # Sparse / Dense
        for i in range(v - 1):
            edges.add((i, i + 1, random.randint(min_capacity, max_capacity)))
        
        e_target = 3 * v if graph_type == 'sparse' else (v * (v - 1)) // 4
        
        while len(edges) < e_target:
            u, w = random.randint(0, v-1), random.randint(0, v-1)
            if u != w: edges.add((u, w, random.randint(min_capacity, max_capacity)))

    # Print Output
    print(f"{v} {len(edges)}")
    print(f"{source} {sink}")
    for u, w, cap in edges:
        print(f"{u} {w} {cap}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--nodes', type=int, required=True)
    parser.add_argument('--type', type=str, choices=['sparse', 'dense', 'complete', 'acyclic', 'grid', 'bipartite'], required=True)
    parser.add_argument('--min-capacity', type=int, default=1)
    parser.add_argument('--max-capacity', type=int, default=1000)
    args = parser.parse_args()
    generate_graph(args.nodes, args.type, args.min_capacity, args.max_capacity)