#!/usr/bin/env python3
"""
Image Segmentation using Push-Relabel Algorithm
Based on Min-Cut Max-Flow Theorem

Steps:
1. Construct the graph: Each pixel is a node, edges connect neighbors
2. Set edge capacities: Based on intensity differences and terminal weights
3. Apply Push-Relabel: Find maximum flow from source to sink
4. Find min-cut: Max-flow equals min-cut (by theorem)
5. Segment the image: Nodes reachable from source = foreground, others = background
"""

import numpy as np
from collections import deque
from PIL import Image
import os
import sys
import time
from typing import List, Tuple, Dict, Set

class PushRelabel:
    """
    Push-Relabel Algorithm implementation for Maximum Flow
    Uses height labels and local push/relabel operations
    More efficient than Edmonds-Karp for dense graphs (like image grids)
    Time Complexity: O(V²E) with FIFO selection, O(V³) in general
    """
    
    def __init__(self, num_vertices: int):
        """
        Initialize the graph with given number of vertices
        Uses sparse representation for memory efficiency
        
        Args:
            num_vertices: Total number of nodes in the graph
        """
        self.n = num_vertices
        # Use dictionaries for sparse capacity and flow representation
        self.capacity = {}  # (u, v) -> capacity
        self.flow = {}      # (u, v) -> flow
        # Adjacency list for efficiency
        self.adj = [[] for _ in range(num_vertices)]
        # Height labels
        self.height = [0] * num_vertices
        # Excess flow at each vertex
        self.excess = [0] * num_vertices
        
        # Statistics
        self.push_count = 0
        self.relabel_count = 0
    
    def add_edge(self, u: int, v: int, cap: int):
        """
        Add an edge from u to v with given capacity
        
        Args:
            u: Source vertex
            v: Destination vertex
            cap: Capacity of the edge
        """
        if cap <= 0:
            return
        
        # Add capacity using sparse representation
        key = (u, v)
        if key in self.capacity:
            self.capacity[key] += cap
        else:
            self.capacity[key] = cap
            # Initialize flow to 0
            self.flow[key] = 0
        
        # Ensure reverse edge exists for flow
        rev_key = (v, u)
        if rev_key not in self.flow:
            self.flow[rev_key] = 0
            self.capacity[rev_key] = 0
        
        # Add to adjacency list if not already present
        if v not in self.adj[u]:
            self.adj[u].append(v)
        if u not in self.adj[v]:
            self.adj[v].append(u)
    
    def push(self, u: int, v: int):
        """
        Push operation: Send flow from u to v
        Precondition: excess[u] > 0, capacity[u][v] > flow[u][v], height[u] = height[v] + 1
        
        Args:
            u: Source vertex
            v: Destination vertex
        """
        # Get current capacity and flow
        cap = self.capacity.get((u, v), 0)
        current_flow = self.flow.get((u, v), 0)
        
        # Calculate the amount of flow to push
        send = min(self.excess[u], cap - current_flow)
        
        if send > 0:
            # Update flows
            self.flow[(u, v)] = current_flow + send
            self.flow[(v, u)] = self.flow.get((v, u), 0) - send
            
            # Update excess
            self.excess[u] -= send
            self.excess[v] += send
            
            self.push_count += 1
    
    def relabel(self, u: int):
        """
        Relabel operation: Increase height of vertex u
        Precondition: excess[u] > 0 and no admissible edges from u
        
        Args:
            u: Vertex to relabel
        """
        # Find minimum height among neighbors with residual capacity
        min_height = float('inf')
        
        for v in self.adj[u]:
            cap = self.capacity.get((u, v), 0)
            current_flow = self.flow.get((u, v), 0)
            if cap > current_flow:
                min_height = min(min_height, self.height[v])
        
        if min_height < float('inf'):
            self.height[u] = min_height + 1
            self.relabel_count += 1
    
    def max_flow(self, source: int, sink: int) -> int:
        """
        Compute maximum flow from source to sink using Push-Relabel algorithm
        Uses FIFO (First-In-First-Out) selection strategy for active vertices
        
        Args:
            source: Source node
            sink: Sink node
            
        Returns:
            Maximum flow value
        """
        # Initialize preflow
        self.height = [0] * self.n
        self.excess = [0] * self.n
        # Flow is already initialized in add_edge
        
        self.push_count = 0
        self.relabel_count = 0
        
        # Set source height to number of vertices
        self.height[source] = self.n
        
        # Saturate all edges from source
        for v in self.adj[source]:
            cap = self.capacity.get((source, v), 0)
            if cap > 0:
                self.flow[(source, v)] = cap
                self.flow[(v, source)] = -cap
                self.excess[v] = cap
                self.excess[source] -= cap
        
        # Queue of active vertices (vertices with positive excess, excluding source and sink)
        active_queue = deque()
        in_queue = [False] * self.n
        
        # Add all vertices with excess to queue
        for i in range(self.n):
            if i != source and i != sink and self.excess[i] > 0:
                active_queue.append(i)
                in_queue[i] = True
        
        # Main loop: process active vertices
        while active_queue:
            u = active_queue.popleft()
            in_queue[u] = False
            
            # Discharge vertex u
            self._discharge(u, source, sink, active_queue, in_queue)
        
        print(f"  Push-Relabel statistics:")
        print(f"    - Push operations: {self.push_count}")
        print(f"    - Relabel operations: {self.relabel_count}")
        
        # Maximum flow is the excess that reached the sink
        return self.excess[sink]
    
    def _discharge(self, u: int, source: int, sink: int, active_queue: deque, in_queue: List[bool]):
        """
        Discharge a vertex by pushing flow to neighbors or relabeling
        
        Args:
            u: Vertex to discharge
            source: Source node
            sink: Sink node
            active_queue: Queue of active vertices
            in_queue: Boolean array indicating if vertex is in queue
        """
        while self.excess[u] > 0:
            # Try to push to all neighbors
            pushed = False
            
            for v in self.adj[u]:
                cap = self.capacity.get((u, v), 0)
                current_flow = self.flow.get((u, v), 0)
                
                # Check if we can push to v (admissible edge)
                if cap > current_flow and self.height[u] == self.height[v] + 1:
                    self.push(u, v)
                    
                    # Add v to queue if it became active and is not source/sink
                    if v != source and v != sink and not in_queue[v] and self.excess[v] > 0:
                        active_queue.append(v)
                        in_queue[v] = True
                    
                    pushed = True
                    
                    # If u has no more excess, we're done
                    if self.excess[u] == 0:
                        break
            
            # If we couldn't push, relabel
            if not pushed:
                self.relabel(u)
                
                # After relabel, if still have excess, add back to queue
                if self.excess[u] > 0:
                    active_queue.append(u)
                    in_queue[u] = True
                break
    
    def get_min_cut(self, source: int) -> Set[int]:
        """
        Get the set of vertices reachable from source in residual graph
        This represents the source side of the min-cut
        
        Args:
            source: Source node
            
        Returns:
            Set of vertices reachable from source
        """
        visited = [False] * self.n
        queue = deque([source])
        visited[source] = True
        reachable = {source}
        
        while queue:
            u = queue.popleft()
            
            for v in self.adj[u]:
                cap = self.capacity.get((u, v), 0)
                current_flow = self.flow.get((u, v), 0)
                
                # Check if there's remaining capacity
                if not visited[v] and cap > current_flow:
                    visited[v] = True
                    reachable.add(v)
                    queue.append(v)
        
        return reachable


class ImageSegmentation:
    """
    Image Segmentation using Graph-Cut with Push-Relabel Algorithm
    """
    
    def __init__(self, image_path: str, smoothness: int = 50, max_dimension: int = 80):
        """
        Initialize image segmentation
        
        Args:
            image_path: Path to input image
            smoothness: Smoothness parameter for neighbor edges
            max_dimension: Maximum width or height (images larger than this will be resized)
                          Default is 80 pixels for reasonable performance with Push-Relabel
        """
        self.image_path = image_path
        self.smoothness = smoothness
        
        # Load and convert image to grayscale
        img = Image.open(image_path).convert('L')
        original_width, original_height = img.size
        
        # Resize if image is too large (to avoid computational explosion)
        if max(original_width, original_height) > max_dimension:
            # Calculate new dimensions while maintaining aspect ratio
            if original_width > original_height:
                new_width = max_dimension
                new_height = int(original_height * max_dimension / original_width)
            else:
                new_height = max_dimension
                new_width = int(original_width * max_dimension / original_height)
            
            img = img.resize((new_width, new_height), Image.LANCZOS)
            print(f"\n⚠️  Image resized: {original_width}×{original_height} → {new_width}×{new_height}")
            print(f"   (Original would require {original_width * original_height:,} nodes)")
            print(f"   (Resized requires {new_width * new_height:,} nodes - {100*new_width*new_height/(original_width*original_height):.1f}% of original)")
        
        self.width, self.height = img.size
        self.pixels = np.array(img, dtype=np.uint8)
        
        print(f"\nImage loaded: {os.path.basename(image_path)}")
        print(f"  Final dimensions: {self.width} × {self.height}")
        print(f"  Total pixels: {self.width * self.height}")
        
        # Warn if still large
        total_pixels = self.width * self.height
        if total_pixels > 10000:
            print(f"  ⚠️  WARNING: Large image! Processing may take several minutes.")
            estimated_time = total_pixels / 3000  # Push-Relabel estimate
            print(f"  Estimated time: {estimated_time:.1f} seconds")
    
    def pixel_to_node(self, x: int, y: int) -> int:
        """Convert pixel coordinates to node index"""
        return y * self.width + x
    
    def node_to_pixel(self, node: int) -> Tuple[int, int]:
        """Convert node index to pixel coordinates"""
        y = node // self.width
        x = node % self.width
        return x, y
    
    def build_graph(self) -> Tuple[PushRelabel, int, int]:
        """
        Step 1 & 2: Construct the graph and set edge capacities
        
        Each pixel is a node. Edges connect:
        - Source to pixels (foreground likelihood)
        - Pixels to sink (background likelihood)
        - Neighboring pixels (smoothness constraint)
        
        Returns:
            Tuple of (graph, source_node, sink_node)
        """
        num_pixels = self.width * self.height
        source = num_pixels      # Source node index
        sink = num_pixels + 1    # Sink node index
        total_nodes = num_pixels + 2
        
        print(f"\nStep 1-2: Building graph...")
        print(f"  Nodes: {total_nodes} ({num_pixels} pixels + source + sink)")
        
        # Create graph
        graph = PushRelabel(total_nodes)
        
        # Step 2: Set edge capacities
        edge_count = 0
        
        print(f"  Adding terminal edges (source ↔ pixels ↔ sink)...")
        # Terminal edges: source to pixels and pixels to sink
        for y in range(self.height):
            for x in range(self.width):
                node = self.pixel_to_node(x, y)
                intensity = int(self.pixels[y, x])
                
                # Foreground terminal weight (bright pixels likely foreground)
                fg_weight = intensity
                
                # Background terminal weight (dark pixels likely background)
                bg_weight = 255 - intensity
                
                # Add edges
                graph.add_edge(source, node, fg_weight)
                graph.add_edge(node, sink, bg_weight)
                edge_count += 2
        
        print(f"  Adding neighbor edges (smoothness constraints)...")
        # Neighbor edges: connect adjacent pixels with smoothness weight
        for y in range(self.height):
            for x in range(self.width):
                node = self.pixel_to_node(x, y)
                
                # Right neighbor
                if x + 1 < self.width:
                    neighbor = self.pixel_to_node(x + 1, y)
                    
                    # Compute edge weight based on intensity difference
                    # Similar intensities = higher weight (harder to cut)
                    intensity_diff = abs(int(self.pixels[y, x]) - int(self.pixels[y, x + 1]))
                    weight = self.smoothness + (255 - intensity_diff) // 5
                    
                    graph.add_edge(node, neighbor, weight)
                    graph.add_edge(neighbor, node, weight)
                    edge_count += 2
                
                # Bottom neighbor
                if y + 1 < self.height:
                    neighbor = self.pixel_to_node(x, y + 1)
                    
                    intensity_diff = abs(int(self.pixels[y, x]) - int(self.pixels[y + 1, x]))
                    weight = self.smoothness + (255 - intensity_diff) // 5
                    
                    graph.add_edge(node, neighbor, weight)
                    graph.add_edge(neighbor, node, weight)
                    edge_count += 2
        
        print(f"  Total edges added: {edge_count}")
        
        return graph, source, sink
    
    def segment(self) -> Tuple[np.ndarray, Dict]:
        """
        Perform complete image segmentation
        
        Steps:
        3. Apply Push-Relabel to find maximum flow
        4. Find min-cut (equals max-flow by theorem)
        5. Segment image based on min-cut
        
        Returns:
            Tuple of (segmented_image, metrics)
        """
        # Step 1-2: Build graph
        start_time = time.time()
        graph, source, sink = self.build_graph()
        build_time = time.time() - start_time
        
        # Step 3: Apply Push-Relabel algorithm
        print(f"\nStep 3: Running Push-Relabel algorithm...")
        flow_start = time.time()
        max_flow_value = graph.max_flow(source, sink)
        flow_time = time.time() - flow_start
        
        print(f"  Maximum flow: {max_flow_value}")
        print(f"  Runtime: {flow_time:.3f} seconds")
        
        # Step 4: Find min-cut
        print(f"\nStep 4: Finding minimum cut...")
        cut_start = time.time()
        source_side = graph.get_min_cut(source)
        cut_time = time.time() - cut_start
        
        # By max-flow min-cut theorem: max_flow = min_cut_value
        print(f"  Min-cut value: {max_flow_value} (equals max-flow)")
        print(f"  Nodes on source side: {len(source_side)}")
        
        # Step 5: Segment the image
        print(f"\nStep 5: Segmenting image...")
        segmented = np.zeros((self.height, self.width), dtype=np.uint8)
        
        foreground_count = 0
        for y in range(self.height):
            for x in range(self.width):
                node = self.pixel_to_node(x, y)
                
                if node in source_side:
                    # Foreground (reachable from source)
                    segmented[y, x] = 255
                    foreground_count += 1
                else:
                    # Background
                    segmented[y, x] = 0
        
        background_count = self.width * self.height - foreground_count
        
        print(f"  Foreground pixels: {foreground_count} ({100*foreground_count/(self.width*self.height):.1f}%)")
        print(f"  Background pixels: {background_count} ({100*background_count/(self.width*self.height):.1f}%)")
        
        total_time = time.time() - start_time
        
        # Collect metrics
        metrics = {
            'algorithm': 'Push-Relabel',
            'filename': os.path.basename(self.image_path),
            'width': self.width,
            'height': self.height,
            'total_pixels': self.width * self.height,
            'max_flow': max_flow_value,
            'foreground_pixels': foreground_count,
            'background_pixels': background_count,
            'foreground_percent': 100 * foreground_count / (self.width * self.height),
            'push_operations': graph.push_count,
            'relabel_operations': graph.relabel_count,
            'build_time': build_time,
            'flow_time': flow_time,
            'cut_time': cut_time,
            'total_time': total_time
        }
        
        return segmented, metrics


def process_image(input_path: str, output_path: str, smoothness: int = 50, max_dimension: int = 80) -> Dict:
    """
    Process a single image for segmentation
    
    Args:
        input_path: Path to input image
        output_path: Path to save segmented image
        smoothness: Smoothness parameter
        max_dimension: Maximum dimension for resizing large images
        
    Returns:
        Dictionary of metrics
    """
    print(f"\n{'='*70}")
    print(f"Processing: {os.path.basename(input_path)}")
    print(f"{'='*70}")
    
    try:
        # Perform segmentation
        seg = ImageSegmentation(input_path, smoothness, max_dimension)
        segmented, metrics = seg.segment()
        
        # Save result
        result_img = Image.fromarray(segmented, mode='L')
        result_img.save(output_path)
        
        print(f"\nSegmentation complete!")
        print(f"  Output saved to: {output_path}")
        print(f"  Total processing time: {metrics['total_time']:.3f} seconds")
        
        return metrics
        
    except Exception as e:
        print(f"\nError processing {input_path}: {e}")
        import traceback
        traceback.print_exc()
        return None


def process_batch(input_dir: str, output_dir: str, smoothness: int = 50, max_dimension: int = 80):
    """
    Process all images in a directory
    
    Args:
        input_dir: Directory containing input images
        output_dir: Directory to save results
        smoothness: Smoothness parameter
        max_dimension: Maximum dimension for resizing (default 80px for Push-Relabel performance)
    """
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Get list of image files
    extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.pgm'}
    image_files = []
    
    for filename in os.listdir(input_dir):
        ext = os.path.splitext(filename)[1].lower()
        if ext in extensions:
            image_files.append(filename)
    
    image_files.sort()
    
    print(f"\n{'='*70}")
    print(f"BATCH PROCESSING - PUSH-RELABEL IMAGE SEGMENTATION")
    print(f"{'='*70}")
    print(f"Input directory: {input_dir}")
    print(f"Output directory: {output_dir}")
    print(f"Images found: {len(image_files)}")
    print(f"Smoothness parameter: {smoothness}")
    print(f"Max dimension (resize): {max_dimension}")
    print(f"\n💡 TIP: Images larger than {max_dimension}×{max_dimension} will be automatically resized")
    print(f"   Push-Relabel is generally faster than Edmonds-Karp for dense graph structures.")
    
    if not image_files:
        print("No images found!")
        return
    
    # Process each image
    all_metrics = []
    successful = 0
    failed = 0
    
    for i, filename in enumerate(image_files, 1):
        input_path = os.path.join(input_dir, filename)
        base_name = os.path.splitext(filename)[0]
        output_path = os.path.join(output_dir, f"{base_name}_output.png")
        
        print(f"\n[{i}/{len(image_files)}] ", end="")
        
        metrics = process_image(input_path, output_path, smoothness, max_dimension)
        
        if metrics:
            all_metrics.append(metrics)
            successful += 1
        else:
            failed += 1
    
    # Generate summary report
    if all_metrics:
        generate_report(all_metrics, output_dir)
    
    print(f"\n{'='*70}")
    print(f"BATCH PROCESSING COMPLETE")
    print(f"{'='*70}")
    print(f"Total images: {len(image_files)}")
    print(f"Successful: {successful}")
    print(f"Failed: {failed}")
    print(f"Results saved to: {output_dir}")


def generate_report(metrics_list: List[Dict], output_dir: str):
    """
    Generate a comprehensive metrics report
    
    Args:
        metrics_list: List of metrics dictionaries
        output_dir: Directory to save report
    """
    report_path = os.path.join(output_dir, "segmentation_metrics.txt")
    
    with open(report_path, 'w') as f:
        f.write("="*70 + "\n")
        f.write("PUSH-RELABEL IMAGE SEGMENTATION - METRICS REPORT\n")
        f.write("="*70 + "\n\n")
        
        f.write(f"Algorithm: Push-Relabel (FIFO variant)\n")
        f.write(f"Time Complexity: O(V²E) with FIFO, O(V³) worst case\n")
        f.write(f"Space Complexity: O(V + E)\n")
        f.write(f"Total images processed: {len(metrics_list)}\n\n")
        
        # Individual image metrics
        f.write("INDIVIDUAL IMAGE RESULTS:\n")
        f.write("-"*70 + "\n\n")
        
        for metrics in metrics_list:
            f.write(f"Image: {metrics['filename']}\n")
            f.write(f"  Dimensions: {metrics['width']} × {metrics['height']}\n")
            f.write(f"  Total pixels: {metrics['total_pixels']:,}\n")
            f.write(f"  Maximum flow: {metrics['max_flow']:,}\n")
            f.write(f"  Foreground: {metrics['foreground_pixels']:,} pixels ({metrics['foreground_percent']:.1f}%)\n")
            f.write(f"  Background: {metrics['background_pixels']:,} pixels ({100-metrics['foreground_percent']:.1f}%)\n")
            f.write(f"  Push operations: {metrics['push_operations']:,}\n")
            f.write(f"  Relabel operations: {metrics['relabel_operations']:,}\n")
            f.write(f"  Build time: {metrics['build_time']:.3f}s\n")
            f.write(f"  Flow computation time: {metrics['flow_time']:.3f}s\n")
            f.write(f"  Cut finding time: {metrics['cut_time']:.3f}s\n")
            f.write(f"  Total time: {metrics['total_time']:.3f}s\n")
            f.write("\n")
        
        # Summary statistics
        f.write("="*70 + "\n")
        f.write("SUMMARY STATISTICS:\n")
        f.write("="*70 + "\n\n")
        
        total_pixels = sum(m['total_pixels'] for m in metrics_list)
        total_time = sum(m['total_time'] for m in metrics_list)
        avg_time = total_time / len(metrics_list)
        avg_flow_time = sum(m['flow_time'] for m in metrics_list) / len(metrics_list)
        total_pushes = sum(m['push_operations'] for m in metrics_list)
        total_relabels = sum(m['relabel_operations'] for m in metrics_list)
        
        f.write(f"Total pixels processed: {total_pixels:,}\n")
        f.write(f"Total processing time: {total_time:.3f}s\n")
        f.write(f"Average time per image: {avg_time:.3f}s\n")
        f.write(f"Average flow computation time: {avg_flow_time:.3f}s\n")
        f.write(f"Total push operations: {total_pushes:,}\n")
        f.write(f"Total relabel operations: {total_relabels:,}\n")
        f.write(f"Average push operations per image: {total_pushes/len(metrics_list):.0f}\n")
        f.write(f"Average relabel operations per image: {total_relabels/len(metrics_list):.0f}\n")
        
        # Performance analysis
        f.write("\n" + "="*70 + "\n")
        f.write("PERFORMANCE ANALYSIS:\n")
        f.write("="*70 + "\n\n")
        
        fastest = min(metrics_list, key=lambda m: m['total_time'])
        slowest = max(metrics_list, key=lambda m: m['total_time'])
        
        f.write(f"Fastest: {fastest['filename']} - {fastest['total_time']:.3f}s\n")
        f.write(f"Slowest: {slowest['filename']} - {slowest['total_time']:.3f}s\n")
        f.write(f"Speed ratio: {slowest['total_time']/fastest['total_time']:.2f}x\n")
        
        # Algorithm efficiency
        avg_pixels_per_sec = total_pixels / total_time
        f.write(f"\nProcessing rate: {avg_pixels_per_sec:,.0f} pixels/second\n")
        
        f.write("\n" + "="*70 + "\n")
        f.write("ALGORITHM ADVANTAGES:\n")
        f.write("="*70 + "\n\n")
        f.write("✓ More efficient than Edmonds-Karp for dense graphs (image grids)\n")
        f.write("✓ Better practical performance on large images\n")
        f.write("✓ Local operations (push/relabel) allow better cache performance\n")
        f.write("✓ Can be parallelized more easily than path-based algorithms\n")
        f.write("✓ No need to repeatedly search for augmenting paths\n")
    
    print(f"\n📊 Metrics report saved to: {report_path}")


def main():
    """Main function to run the segmentation"""
    
    # Check arguments
    if len(sys.argv) < 2:
        print("Usage:")
        print("  Single image: python push_relabel_segmentation.py <image_path> [output_path]")
        print("  Batch mode:   python push_relabel_segmentation.py --batch <input_dir> [output_dir]")
        print("\nOptional parameters:")
        print("  --smoothness <value>  : Smoothness parameter (default: 50)")
        print("  --max-dim <value>     : Maximum dimension for resizing (default: 150)")
        sys.exit(1)
    
    # Parse arguments
    smoothness = 50
    max_dimension = 80  # Default to 80px for better performance with Push-Relabel
    
    # Check for optional parameters
    args = sys.argv[1:]
    if '--smoothness' in args:
        idx = args.index('--smoothness')
        smoothness = int(args[idx + 1])
        args.pop(idx)
        args.pop(idx)
    
    if '--max-dim' in args:
        idx = args.index('--max-dim')
        max_dimension = int(args[idx + 1])
        args.pop(idx)
        args.pop(idx)
    
    # Check for batch mode
    if '--batch' in args:
        # Batch processing
        idx = args.index('--batch')
        input_dir = args[idx + 1]
        output_dir = args[idx + 2] if len(args) > idx + 2 else os.path.join(input_dir, 'segmented')
        
        process_batch(input_dir, output_dir, smoothness, max_dimension)
    else:
        # Single image processing
        input_path = args[0]
        
        # Generate output path
        if len(args) > 1:
            output_path = args[1]
        else:
            base_name = os.path.splitext(os.path.basename(input_path))[0]
            output_dir = os.path.dirname(input_path) or '.'
            output_path = os.path.join(output_dir, f"{base_name}_segmented.png")
        
        process_image(input_path, output_path, smoothness, max_dimension)


if __name__ == "__main__":
    main()
